import os
import hashlib
import json
from datetime import datetime
import logging
import sqlite3
from typing import Optional, List

logger = logging.getLogger("Database")

# DB Choice and status flag
USE_MONGO = False
mongo_client = None
mongo_db = None

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
SQLITE_DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "derm_ai.db")

import time
for attempt in range(5):
    try:
        from pymongo import MongoClient
        # Connect with a timeout to verify if MongoDB is reachable
        mongo_client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=2000)
        mongo_client.admin.command('ping')
        mongo_db = mongo_client['derm_ai']
        USE_MONGO = True
        logger.info(f"✅ Connected to MongoDB at {MONGO_URI} (Attempt {attempt+1})")
        break
    except Exception as e:
        if attempt < 4:
            logger.warning(f"⚠️ MongoDB connection attempt {attempt+1} failed ({e}). Retrying in 2 seconds...")
            time.sleep(2)
        else:
            logger.warning(f"⚠️ MongoDB connection failed after 5 attempts ({e}). Falling back to SQLite database at {SQLITE_DB_PATH}")
            USE_MONGO = False


def hash_password(password: str) -> str:
    # PBKDF2 with SHA-256 for secure hashing
    salt = os.urandom(16)
    pw_hash = hashlib.pbkdf2_hmac(
        'sha256', 
        password.encode('utf-8'), 
        salt, 
        100000
    )
    return salt.hex() + ":" + pw_hash.hex()

def verify_password(password: str, hashed_stored: str) -> bool:
    try:
        salt_hex, hash_hex = hashed_stored.split(":")
        salt = bytes.fromhex(salt_hex)
        expected_hash = bytes.fromhex(hash_hex)
        pw_hash = hashlib.pbkdf2_hmac(
            'sha256', 
            password.encode('utf-8'), 
            salt, 
            100000
        )
        return hmac_compare(pw_hash, expected_hash)
    except Exception as e:
        logger.error(f"Password verification error: {e}")
        return False

def hmac_compare(a: bytes, b: bytes) -> bool:
    import hmac
    return hmac.compare_digest(a, b)

def init_db():
    if USE_MONGO:
        try:
            # Create unique index on username
            mongo_db.users.create_index("username", unique=True)
            logger.info("MongoDB unique index on 'username' verified.")
            
            # Check default admin user
            admin = mongo_db.users.find_one({"username": "admin"})
            if not admin:
                admin_hash = hash_password("admin123")
                mongo_db.users.insert_one({
                    "username": "admin",
                    "password_hash": admin_hash
                })
                logger.info("Default 'admin' user created in MongoDB.")
        except Exception as e:
            logger.error(f"Failed to initialize MongoDB indices/admin: {e}")
    else:
        try:
            conn = sqlite3.connect(SQLITE_DB_PATH)
            cursor = conn.cursor()
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL
            );
            """)
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                predictions TEXT,
                ocr_text TEXT,
                explanation TEXT,
                heatmap TEXT,
                disclaimer TEXT
            );
            """)
            
            # Add default admin user if not exists
            cursor.execute("SELECT id FROM users WHERE username = 'admin'")
            if not cursor.fetchone():
                admin_hash = hash_password("admin123")
                cursor.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", ("admin", admin_hash))
                logger.info("Default 'admin' user created in SQLite.")
            conn.commit()
            conn.close()
        except Exception as e:
            logger.error(f"Failed to initialize SQLite database: {e}")

def register_user(username: str, password: str) -> Optional[dict]:
    pw_hash = hash_password(password)
    if USE_MONGO:
        try:
            # Check if user already exists
            if mongo_db.users.find_one({"username": username}):
                return None
            
            result = mongo_db.users.insert_one({
                "username": username,
                "password_hash": pw_hash
            })
            return {"id": str(result.inserted_id), "username": username}
        except Exception as e:
            logger.error(f"MongoDB registration error: {e}")
            return None
    else:
        try:
            conn = sqlite3.connect(SQLITE_DB_PATH)
            cursor = conn.cursor()
            cursor.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, pw_hash))
            user_id = cursor.lastrowid
            conn.commit()
            conn.close()
            return {"id": str(user_id), "username": username}
        except sqlite3.IntegrityError:
            return None
        except Exception as e:
            logger.error(f"SQLite registration error: {e}")
            return None

def authenticate_user(username: str, password: str) -> Optional[dict]:
    if USE_MONGO:
        try:
            user = mongo_db.users.find_one({"username": username})
            if user and verify_password(password, user["password_hash"]):
                return {"id": str(user["_id"]), "username": user["username"]}
            return None
        except Exception as e:
            logger.error(f"MongoDB login error: {e}")
            return None
    else:
        try:
            conn = sqlite3.connect(SQLITE_DB_PATH)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
            row = cursor.fetchone()
            conn.close()
            if row and verify_password(password, row["password_hash"]):
                return {"id": str(row["id"]), "username": row["username"]}
            return None
        except Exception as e:
            logger.error(f"SQLite login error: {e}")
            return None

def save_analysis_history(user_id: str, predictions: list, ocr_text: str, explanation: str, heatmap: str, disclaimer: str = "Bu analiz tıbbi bir teşhis değildir. Kararlar lisanslı bir tıp uzmanı tarafından verilmelidir.") -> bool:
    timestamp = datetime.utcnow().isoformat()
    if USE_MONGO:
        try:
            mongo_db.history.insert_one({
                "user_id": user_id,
                "timestamp": timestamp,
                "predictions": predictions,
                "ocr_text": ocr_text,
                "explanation": explanation,
                "heatmap": heatmap,
                "disclaimer": disclaimer
            })
            return True
        except Exception as e:
            logger.error(f"Failed to save history in MongoDB: {e}")
            return False
    else:
        try:
            conn = sqlite3.connect(SQLITE_DB_PATH)
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO history (user_id, timestamp, predictions, ocr_text, explanation, heatmap, disclaimer)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (user_id, timestamp, json.dumps(predictions), ocr_text, explanation, heatmap, disclaimer))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            logger.error(f"Failed to save history in SQLite: {e}")
            return False

def get_user_history(user_id: str) -> List[dict]:
    history_list = []
    if USE_MONGO:
        try:
            cursor = mongo_db.history.find({"user_id": user_id}).sort("timestamp", -1)
            for doc in cursor:
                history_list.append({
                    "id": str(doc["_id"]),
                    "timestamp": doc["timestamp"],
                    "result": {
                        "predictions": doc.get("predictions", []),
                        "ocr_text": doc.get("ocr_text", ""),
                        "explanation": doc.get("explanation", ""),
                        "heatmap": doc.get("heatmap", None),
                        "disclaimer": doc.get("disclaimer", "Bu analiz tıbbi bir teşhis değildir. Kararlar lisanslı bir tıp uzmanı tarafından verilmelidir.")
                    }
                })
        except Exception as e:
            logger.error(f"Failed to load history from MongoDB: {e}")
    else:
        try:
            conn = sqlite3.connect(SQLITE_DB_PATH)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM history WHERE user_id = ? ORDER BY timestamp DESC", (user_id,))
            rows = cursor.fetchall()
            conn.close()
            for row in rows:
                try:
                    preds = json.loads(row["predictions"]) if row["predictions"] else []
                except Exception:
                    preds = []
                history_list.append({
                    "id": str(row["id"]),
                    "timestamp": row["timestamp"],
                    "result": {
                        "predictions": preds,
                        "ocr_text": row["ocr_text"],
                        "explanation": row["explanation"],
                        "heatmap": row["heatmap"],
                        "disclaimer": row["disclaimer"] or "Bu analiz tıbbi bir teşhis değildir. Kararlar lisanslı bir tıp uzmanı tarafından verilmelidir."
                    }
                })
        except Exception as e:
            logger.error(f"Failed to load history from SQLite: {e}")
    return history_list
