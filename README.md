# DermAI: Multi-Modal Dermatology Assistant

DermAI is an AI-powered dermatological analysis platform that fuses visual lesion imagery with clinical reports (PDF) using state-of-the-art Deep Learning (Swin Transformer + EVA-02 Ensemble), OCR (PaddleOCR + PyMuPDF native extraction), and Multi-RAG (ChromaDB + Gemini).

## 🚀 Quick Start (Docker)

To run the entire platform with a single command:

### Before running
1. **Place Models**: Ensure the following checkpoints are present in `backend/outputs/`:
   - `skin_eva02_base_patch14_448.mim_in22k_ft_in22k_in1k_final_tta.pth`
   - `skin_swin_base_patch4_window12_384.ms_in22k_ft_in1k_final.pth`
2. **Docker Ready**: Make sure Docker Desktop or Docker Engine is running on your host machine.
3. **Run Compose**:
   ```bash
   docker compose up --build
   ```
4. **Access**:
   - **Frontend**: [http://localhost:5173](http://localhost:5173)
   - **Backend Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)
5. **Login Credentials**:
   - **Username**: `admin`
   - **Password**: `admin123`


For detailed Docker instructions, see [DOCKER_GUIDE.md](DOCKER_GUIDE.md).

## 🛠️ Local Development

### Prerequisites
- Docker (for MongoDB running on `localhost:27017` - otherwise the backend automatically falls back to SQLite `derm_ai.db`)

### Backend
1. `cd backend`
2. `pip install -r requirements.txt`
3. `python -m uvicorn app.main:app --port 8000 --reload`

### Frontend
1. `cd frontend`
2. `npm install`
3. `npm run dev`

For testing and validation details, see [TESTING_CHECKLIST.md](TESTING_CHECKLIST.md) and [AI_VALIDATION_REPORT.md](AI_VALIDATION_REPORT.md).

---
*DermAI Graduation Project - 2026*
