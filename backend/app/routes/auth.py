from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
from typing import Optional
import hmac
import hashlib
import time
import os
import logging
from app.database import register_user, authenticate_user

logger = logging.getLogger("Auth-Route")
router = APIRouter()

SECRET_KEY = os.getenv("SECRET_KEY", "derm_ai_secret_key_123456_secure").encode('utf-8')
TOKEN_EXPIRE_SECONDS = 7 * 24 * 3600  # 7 days

security_scheme = HTTPBearer(auto_error=False)

# Schemas
class RegisterRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=4)

class LoginRequest(BaseModel):
    username: str
    password: str

class AuthResponse(BaseModel):
    access_token: str
    token_type: str
    username: str

# Token Helpers
def generate_token(user_id: str, username: str) -> str:
    expires_at = int(time.time()) + TOKEN_EXPIRE_SECONDS
    payload = f"{user_id}:{username}:{expires_at}"
    signature = hmac.new(SECRET_KEY, payload.encode('utf-8'), hashlib.sha256).hexdigest()
    return f"{payload}:{signature}"

def verify_token(token: str) -> Optional[dict]:
    try:
        parts = token.split(":")
        if len(parts) != 4:
            return None
        user_id_str, username, expires_at_str, signature = parts
        
        # Check expiration
        expires_at = int(expires_at_str)
        if time.time() > expires_at:
            logger.warning("Token expired.")
            return None
            
        # Verify signature
        payload = f"{user_id_str}:{username}:{expires_at_str}"
        expected_signature = hmac.new(SECRET_KEY, payload.encode('utf-8'), hashlib.sha256).hexdigest()
        
        if hmac.compare_digest(signature, expected_signature):
            return {"id": user_id_str, "username": username}
        return None
    except Exception as e:
        logger.error(f"Error verifying token: {e}")
        return None

# Dependency to get current user
async def get_current_user(credentials: Optional[HTTPAuthorizationCredentials] = Depends(security_scheme)) -> Optional[dict]:
    if not credentials:
        return None
    return verify_token(credentials.credentials)

@router.post("/register", response_model=AuthResponse)
async def register(data: RegisterRequest):
    user = register_user(data.username, data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Bu kullanıcı adı zaten alınmış"
        )
    
    token = generate_token(user["id"], user["username"])
    return {
        "access_token": token,
        "token_type": "bearer",
        "username": user["username"]
    }

@router.post("/login", response_model=AuthResponse)
async def login(data: LoginRequest):
    user = authenticate_user(data.username, data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Geçersiz kullanıcı adı veya şifre"
        )
    
    token = generate_token(user["id"], user["username"])
    return {
        "access_token": token,
        "token_type": "bearer",
        "username": user["username"]
    }

