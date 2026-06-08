# 🐳 DermAI Docker Deployment Guide

This guide explains how to build and run the DermAI platform using Docker and Docker Compose.

## 🏗️ Project Structure
```text
DermAI/
├── backend/
│   ├── Dockerfile
│   └── outputs/
│       ├── skin_eva02_base_patch14_448.mim_in22k_ft_in22k_in1k_final_tta.pth  <-- Place EVA-02 model here
│       └── skin_swin_base_patch4_window12_384.ms_in22k_ft_in1k_final.pth       <-- Place Swin model here
├── frontend/
│   ├── Dockerfile
│   └── .env
└── docker-compose.yml
```

## 🚀 Quick Start

### 1. Place the AI Models
Before building, ensure the EVA-02 and Swin checkpoints are in the correct locations:
- **Paths**:
  - `backend/outputs/skin_eva02_base_patch14_448.mim_in22k_ft_in22k_in1k_final_tta.pth`
  - `backend/outputs/skin_swin_base_patch4_window12_384.ms_in22k_ft_in1k_final.pth`

### 2. Build and Run
Execute the following command in the project root:
```bash
# Start MongoDB container locally
docker run -d --name mongodb -p 27017:27017 mongo:latest

# Start application services
docker compose up --build
```

### 3. Access the Platform
- **Frontend**: [http://localhost:5173](http://localhost:5173)
- **Backend Health**: [http://localhost:8000/health](http://localhost:8000/health)
- **API Documentation**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **Default Login**:
  - **Username**: `admin`
  - **Password**: `admin123`

---

## 🔍 Verification Steps

1. **Check Backend Logs**: Ensure you see:
   - `✅ Model eva02_base_patch14_448 loaded successfully`
   - `✅ Model swin_base_patch4_window12_384 loaded successfully`
   - `✅ Ensemble AI Inference Engine is READY`
   - `✅ Connected to MongoDB` (or fallback to SQLite warnings)
2. **Test Health Check**: `curl http://localhost:8000/health` should return `{"status":"healthy","version":"1.0.0"}`.
3. **Run Analysis**: Upload a skin lesion image and clinical report PDF via the frontend and verify that multimodal predictions are saved in the persistent history.

## 🛠️ Troubleshooting

### Model Loading Fails
- **Error**: `❌ Ensemble Models failed to load completely` or `503 Service Unavailable`.
- **Fix**: Ensure both `.pth` weight files exist in `backend/outputs/`. Check the volume mounts in `docker-compose.yml`.

### Port Conflicts
- **Error**: `Bind for 0.0.0.0:8000 failed: port is already allocated`.
- **Fix**: Stop any local instances of Uvicorn running on port 8000 or 5173.

### Frontend API Connection
- **Issue**: Analysis fails with `Network Error`.
- **Reason**: The browser runs on your host machine, so it must use `http://127.0.0.1:8000` to reach the backend. Ensure the frontend's `.env` specifies `VITE_API_BASE_URL=http://127.0.0.1:8000/api`.

---
*DermAI Graduation Project - 2026*
