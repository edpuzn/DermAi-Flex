# 🏥 DermAI: Final System Status & Presentation Guide

## 1. System Components & Startup Order
The system is architected for high availability during a live presentation.

1.  **MongoDB (Docker)**: Database storing user credentials and patient history.
    - *Port*: `27017`
2.  **Backend (FastAPI)**: Initializes AI ensemble model, OCR engine, and ChromaDB vector store.
    - *Startup Time*: ~15-20 seconds (loads Swin and EVA-02 weights).
    - *Health Check*: Available at `/health` once fully ready.
3.  **Frontend (Vue 3)**: Serves the visual dashboard, connects to Backend `/api`.

## 2. Docker Service Map
| Service | Image | Internal Port | External Port | Role |
|---------|-------|---------------|---------------|------|
| `mongodb` | `mongo:latest` | 27017 | 27017 | Database Storage |
| `backend` | `python:3.11` | 8000 | 8000 | AI Inference, OCR, RAG Engine |
| `frontend` | `node:18` | 5173 | 5173 | Dashboard & Verification UI |

## 3. Runtime Reliability Features
- **Fail-Safe Inference**: If any model checkpoint is missing, the backend returns a `503 Service Unavailable` error, and the UI displays a clean error message instead of crashing.
- **Fail-Safe Database**: If MongoDB connection is lost or offline, the backend automatically falls back to SQLite (`derm_ai.db` in `backend/app/`) to ensure the application remains fully functional without any setup.
- **Single-Threaded OCR**: PaddleOCR is locked to a single thread (`cpu_threads=1`) on macOS to prevent OpenMP/OpenBLAS deadlocks.
- **Native PDF Extraction**: Digital PDFs bypass image-conversion OCR entirely, extracting text natively in <0.05s via PyMuPDF.

## 4. Presentation Checklist
- [ ] Docker Desktop/Engine is running.
- [ ] Port 8000, 5173, and 27017 are free.
- [ ] `backend/outputs/skin_eva02...` and `skin_swin...` weight files are present.
- [ ] Run `docker run -d --name mongodb -p 27017:27017 mongo:latest` (to start MongoDB).
- [ ] Run `docker compose up --build` (to start application services).
- [ ] Open `http://localhost:5173/login`.
- [ ] Log in using the admin account:
  - **Username**: `admin`
  - **Password**: `admin123`

## 5. Technical Specs
- **Expected RAM Usage**: 
  - Backend: 2.5GB - 4GB (Models + OCR + ChromaDB).
  - Frontend: 150MB.
- **Max Upload Size**: 10MB (enforced via backend).
- **Request Timeout**: 60 seconds (enforced via frontend).

## 6. Known Runtime Risks
- **CPU Inference**: On machines without NVIDIA GPUs (such as macOS local CPU), visual inference timing will take around 10 seconds per image upload.
- **Scanned PDF Fallback**: Scanned PDFs will fall back to OCR, which takes ~5-10 seconds to execute, whereas digital PDFs extract text instantly.

---
**Status**: 🟢 **STABLE & PRODUCTION-READY**
*Validated for Windows (WSL2), Linux, and macOS (Apple Silicon).*
