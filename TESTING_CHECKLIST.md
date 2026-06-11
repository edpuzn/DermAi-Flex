# 🧪 DermAI Testing Checklist

This document provides instructions for running and verifying the DermAI system end-to-end.

## 🏗️ Environment Setup

### 1. Backend Setup
- **Directory**: `backend/`
- **Requirements**: `pip install -r requirements.txt`
- **Model Checkpoints**: Ensure the following files exist in `backend/outputs/`:
  - `skin_eva02_base_patch14_448.mim_in22k_ft_in22k_in1k_final_tta.pth`
  - `skin_swin_base_patch4_window12_384.ms_in22k_ft_in1k_final.pth`
- **Command**: 
  ```bash
  cd backend
  python -m uvicorn app.main:app --port 8000 --reload
  ```
- **Verification**: Open `http://127.0.0.1:8000/health` in your browser. You should see `{"status": "healthy", "version": "1.0.0", "model_loaded": true}`.

### 2. Frontend Setup
- **Directory**: `frontend/`
- **Install**: `npm install`
- **Command**: `npm run dev`
- **Base URL**: The frontend is configured to talk to `http://127.0.0.1:8000/api` via `.env` environment variables.

---

## 🔍 Testing Pipeline

### 🟢 Phase 1: Health & Database Checks
- [ ] Backend starts without errors (`✅ Ensemble AI Inference Engine is READY` should appear in logs).
- [ ] MongoDB container is running (via Docker Compose) or SQLite database `derm_ai.db` falls back automatically.
- [ ] Log in via frontend using the default admin account:

  - **Username**: `admin`
  - **Password**: `admin123`
- [ ] Or register a new account and verify it creates a database entry.

### 🟡 Phase 2: Multimodal Analysis (Image + PDF)
- [ ] Navigate to the Dashboard.
- [ ] Upload a dermatological image (JPG/PNG) under the "Klinik Görüntü" or "Çoklu Modalite" card.
- [ ] Upload a digital medical report (PDF) under the "Medikal Rapor" or "Çoklu Modalite" card.
- [ ] Click "Analizi Başlat" (Run Analysis).
- [ ] **Expectation**: Redirects to the Result Page in ~10 seconds.
- [ ] **Verification**: Result Page shows top predictions, native PDF text extracted inside the OCR section, and the synthesized RAG explanation.
- [ ] **Verification**: Click the logout button, log in again, and confirm the analysis entry appears under user History logs.

---

## 🛠️ Common Errors & Fixes

| Error | Cause | Fix |
|-------|-------|-----|
| `Ensemble Models failed to load` | Weight files missing in `outputs/` | Ensure both Swin and EVA-02 `.pth` files are in `backend/outputs/`. |
| `CORS Error` | Backend not allowing origins | Check `CORSMiddleware` in `app/main.py`. |
| `OCR Hangs / High CPU` | OpenMP multi-threading deadlock | Set `OMP_NUM_THREADS=1` and `cpu_threads=1` in `engine.py` (already resolved). |
| `Connection Refused` | Backend or database not running | Restart local services / ensure Docker Compose is fully running. |


## 📐 Model Specifications
- **Architecture**: Swin Transformer + EVA-02 Ensemble
- **Input Size**: Swin (384x384), EVA-02 (448x448)
- **Output**: 7 Classes (Turkish category names corresponding to ISIC standards)

---
*DermAI Graduation Project - 2026*
