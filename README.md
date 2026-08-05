# DermAI: Multi-Modal Dermatology Assistant

DermAI is an AI-powered dermatological analysis platform that fuses visual lesion imagery with clinical reports (PDF) using state-of-the-art Deep Learning (Swin Transformer + EVA-02 Ensemble), OCR (PaddleOCR + PyMuPDF native extraction), and Multi-RAG (ChromaDB + Gemini).

---

## 📸 Application Showcase / Uygulama Görselleri

Here is a visual overview of the DermAI clinical portal in action:

<table align="center" width="100%">
  <tr>
    <td align="center" width="50%">
      <b>1. Portal Entry / Ana Giriş Ekranı</b><br/>
      <img src="Screenshot 2026-06-18 at 01.44.50.png" width="100%" alt="Portal Entry"/>
      <p><i>Sleek landing interface for professional dermatologist logins.</i></p>
    </td>
    <td align="center" width="50%">
      <b>2. Multimodal Upload Panel / Analiz Paneli</b><br/>
      <img src="Screenshot 2026-06-18 at 01.45.04.png" width="100%" alt="Upload Panel"/>
      <p><i>Supports drag-and-drop clinical imagery and medical PDF reports.</i></p>
    </td>
  </tr>
  <tr>
    <td align="center" colspan="2">
      <b>3. Integrated Diagnostic Analysis / Entegre Analiz Raporu</b><br/>
      <img src="Screenshot 2026-06-18 at 01.46.56.png" width="90%" alt="Diagnostic Report"/>
      <p><i>Fuses visual prediction confidence scores with AI generated RAG explanations.</i></p>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <b>4. Grad-CAM Lesion Heatmap / Detaylı Aktivasyon Haritası</b><br/>
      <img src="Screenshot 2026-06-18 at 01.47.07.png" width="100%" alt="Grad-CAM Map"/>
      <p><i>Highlights features in the lesion image that contributed most to the model's prediction.</i></p>
    </td>
    <td align="center" width="50%">
      <b>5. Probabilistic Predictions / Teşhis Olasılık Dağılımları</b><br/>
      <img src="Screenshot 2026-06-18 at 01.47.21.png" width="100%" alt="Predictions Chart"/>
      <p><i>Breaks down the top clinical condition candidates with strict percentage scores.</i></p>
    </td>
  </tr>
</table>

---


## 🚀 Quick Start (Docker)

To run the entire platform with a single command:

### Before running
1. **Place Models**: Ensure the following checkpoints are present in `backend/outputs/`:
   - `skin_eva02_base_patch14_448.mim_in22k_ft_in22k_in1k_final_tta.pth`
   - `skin_swin_base_patch4_window12_384.ms_in22k_ft_in1k_final.pth`
2. **Environment Setup (API Key)**:
   - Create a `.env` file in the **root directory** and copy `backend/.env.example` contents into it.
   - Set your Gemini API Key:
     ```env
     GEMINI_API_KEY=your_actual_api_key_here
     ```
3. **Docker Ready**: Make sure Docker Desktop or Docker Engine is running on your host machine.
4. **Run Compose**:
   ```bash
   docker compose up --build
   ```
5. **Access**:
   - **Frontend**: [http://localhost:5173](http://localhost:5173)
   - **Backend Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)
6. **Login Credentials**:
   - **Username**: `admin`
   - **Password**: `admin123`

For detailed Docker instructions, see [DOCKER_GUIDE.md](DOCKER_GUIDE.md).

## 🛠️ Local Development

### Prerequisites
- Docker (for MongoDB running on `localhost:27017` - otherwise the backend automatically falls back to SQLite `derm_ai.db`)
- Create `backend/.env` by copying `backend/.env.example` and adding your API key:
  ```bash
  cp backend/.env.example backend/.env
  ```

### Backend
1. `cd backend`
2. `pip install -r requirements.txt`
3. `python -m uvicorn app.main:app --port 8000 --reload`

### Frontend
1. `cd frontend`
2. `npm install --legacy-peer-deps`
3. `npm run dev`

For testing and validation details, see [TESTING_CHECKLIST.md](TESTING_CHECKLIST.md) and [AI_VALIDATION_REPORT.md](AI_VALIDATION_REPORT.md).

---
*DermAI Graduation Project - 2026*
