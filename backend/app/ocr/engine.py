import os
# Prevent OpenMP and BLAS libraries from deadlocking in multi-threaded environments on macOS
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"

import paddle
from paddleocr import PaddleOCR
import numpy as np
from PIL import Image
import io
import logging
import time

logger = logging.getLogger("OCR-Pipeline")

class OCREngine:
    def __init__(self):
        try:
            # Fully compatible flags for PaddleOCR 2.7.3 configured for macOS CPU stability
            self.ocr = PaddleOCR(
                use_angle_cls=False, 
                lang='en', 
                use_gpu=False, 
                show_log=False,
                cpu_threads=1
            ) 
            logger.info("✅ OCR Engine initialized with PaddleOCR (Single-threaded).")
        except Exception as e:
            logger.error(f"❌ Failed to initialize OCR Engine: {e}")
            raise e

    def _clean_pii(self, text):
        """
        Kişisel verileri (İsim, T.C., Tarih vb.) metinden temizler.
        """
        import re
        # Filtreleme desenleri
        patterns = [
            r"Adı\s*[:\/]\s*[A-ZÇĞİÖŞÜa-zçğıöşü\s]+", # İsim
            r"Soyadı\s*[:\/]\s*[A-ZÇĞİÖŞÜa-zçğıöşü\s]+", # Soyisim
            r"TC\s*Kimlik\s*No\s*[:\/]\s*\d+", # TC No
            r"Doğum\s*Tarihi\s*[:\/]\s*[\d\.]+", # Doğum Tarihi
            r"Cinsiyet\s*[:\/]\s*[A-ZÇĞİÖŞÜa-zçğıöşü]+", # Cinsiyet
            r"\b\d{11}\b", # Herhangi bir 11 haneli sayı (TC olabilir)
        ]
        
        cleaned = text
        for pattern in patterns:
            cleaned = re.sub(pattern, "[GİZLİ VERİ]", cleaned, flags=re.IGNORECASE)
        
        return cleaned

    def extract_text(self, file_bytes):
        full_text = ""
        try:
            # Check if it's a PDF
            if file_bytes.startswith(b"%PDF"):
                logger.info("Processing PDF document. Attempting native text extraction first...")
                import fitz
                doc = fitz.open(stream=file_bytes, filetype="pdf")
                
                # 1. Try native text extraction (extremely fast and doesn't require PaddleOCR)
                native_text = ""
                for page in doc:
                    native_text += page.get_text() + " "
                
                native_text = self.clean_text(native_text)
                if native_text.strip():
                    logger.info("✅ Native PDF text extraction successful!")
                    doc.close()
                    return native_text
                
                # 2. Fallback to OCR if no native text exists (scanned PDF)
                logger.info("⚠️ No native text found. Falling back to OCR...")
                if not self.ocr:
                    logger.warning("OCR Engine is not initialized. Skipping OCR fallback.")
                    doc.close()
                    return ""
                
                for page in doc:
                    pix = page.get_pixmap()
                    img_bytes = pix.tobytes("png")
                    img = Image.open(io.BytesIO(img_bytes)).convert('RGB')
                    img_np = np.array(img)
                    
                    result = self.ocr.ocr(img_np)
                    if result:
                        for idx in range(len(result)):
                            res = result[idx]
                            if res:
                                for line in res:
                                    full_text += line[1][0] + " "
                doc.close()
            else:
                # Process as Image
                logger.info("Processing image via OCR...")
                if not self.ocr:
                    logger.warning("OCR Engine is not initialized. Skipping image OCR.")
                    return ""
                img = Image.open(io.BytesIO(file_bytes)).convert('RGB')
                img_np = np.array(img)
                result = self.ocr.ocr(img_np)
                if result:
                    for idx in range(len(result)):
                        res = result[idx]
                        if res:
                            for line in res:
                                full_text += line[1][0] + " "
            return full_text
        except Exception as e:
            logger.error(f"OCR processing failed: {e}")
            raise RuntimeError(f"OCR Pipeline Error: {str(e)}")

    def clean_text(self, text):
        if not text:
            return ""
        import re
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

ocr_engine = OCREngine()

