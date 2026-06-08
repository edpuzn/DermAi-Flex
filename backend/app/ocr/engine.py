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
        if not text:
            return ""
            
        import re
        MASK = "[GİZLİ VERİ]"
        
        # 1. Direct regex replacements for standalone identifiers (independent of labels)
        email_pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b"
        text = re.sub(email_pattern, MASK, text)
        
        tc_pattern = r"\b\d{11}\b|\b\d{3}\s\d{3}\s\d{3}\s\d{2}\b"
        text = re.sub(tc_pattern, MASK, text)
        
        phone_pattern = r"\b(?:\+?90[\s-]?)?0?\d{3}[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}\b"
        text = re.sub(phone_pattern, MASK, text)

        # Keywords that indicate we should stop consuming values for a label
        KEYWORDS = {
            "tc", "t.c.", "t.c", "kimlik", "no", "doğum", "dogum", "do·um", "do?um", "yeri", "yılı", "yili", 
            "tarihi", "tar", "tarih", "cinsiyet", "yaş", "yas", "kabul", "protokol", "barkod", 
            "doktor", "dr", "hekim", "poliklinik", "örnek", "ornek", "laboratuvar", "rap", 
            "tel", "gsm", "telefon", "e-posta", "email", "e-mail", "posta", "baba", "anne", 
            "adres", "kurum", "tahlil", "test", "bulgu", "sonuç", "sonuc", "hasta", "patient",
            "ad", "soyad", "adı", "adi", "ad·", "ad?", "soyadı", "soyadi", "soyad·", "soyad?", "name", 
            "surname", "age", "gender", "birth", "place", "date"
        }

        # Define label rules: (regex_pattern, max_words, is_name)
        # Note: We specify explicit \b word boundaries in the patterns themselves.
        label_rules = [
            (r"\bhasta\s+ad[ıi·1l\?\s]+(?:\s+soyad[ıi·1l\?\s]?)?", 4, True),
            (r"\bad[ıi·1l\?\s]+\s+soyad[ıi·1l\?\s]?", 4, True),
            (r"\bad\s+soyad\b", 4, True),
            (r"\bhasta\s+ad[ıi·1l\?\s]+", 3, True),
            (r"\bpatient\s+name\b", 4, True),
            (r"\bname\b", 3, True),
            (r"\bsurname\b", 3, True),
            (r"\bsoyad[ıi·1l\?\s]+", 3, True),
            
            (r"\bdo[gğ·o\?\s]+um\s+yeri\s*/\s*tarihi\b", 4, False),
            (r"\bdo[gğ·o\?\s]+um\s+tarihi\b", 3, False),
            (r"\bbirth\s+date\b", 3, False),
            (r"\bdo[gğ·o\?\s]+um\s+yeri\b", 3, False),
            (r"\bbirth\s+place\b", 3, False),
            (r"\bd\.tarihi\b", 2, False),
            (r"\bd\.tar\b", 2, False),
            
            (r"\bcinsiyet\b", 2, False),
            (r"\bgender\b", 2, False),
            
            (r"\btelefon\b", 3, False),
            (r"\btel\b", 3, False),
            (r"\bgsm\b", 3, False),
            (r"\bphone\b", 3, False),
            
            (r"\be-posta\b", 2, False),
            (r"\beposta\b", 2, False),
            (r"\bemail\b", 2, False),
            (r"\be-mail\b", 2, False),

            (r"\btc\s*kimlik(?:\s*no)?\b", 2, False),
            (r"\bt\.c\.\s*kimlik(?:\s*no)?\b", 2, False),
            (r"\btc\s*no\b", 2, False),
            (r"\bt\.c\.\s*no\b", 2, False),
            (r"\bidentity\s*no\b", 2, False),
            (r"\bid\s*no\b", 2, False),
            (r"\bid\b", 2, False),
            (r"\bkabul\s*no\b", 2, False),
            (r"\bprotokol\s*no\b", 2, False),
            (r"\bhasta\s*no\b", 2, False),
            (r"\bbarkod\s*no\b", 2, False),
        ]

        combined_labels_pat = "|".join(f"(?:{rule[0]})" for rule in label_rules)
        
        matches = list(re.finditer(combined_labels_pat, text, flags=re.IGNORECASE))
        if not matches:
            return text

        matches.sort(key=lambda m: m.start())

        result_parts = []
        last_idx = 0

        for idx, match in enumerate(matches):
            result_parts.append(text[last_idx:match.start()])
            label_text = match.group(0)
            
            is_name = False
            max_words = 3
            for rule_pat, r_max, r_name in label_rules:
                if re.match(f"^{rule_pat}$", label_text, re.IGNORECASE):
                    max_words = r_max
                    is_name = r_name
                    break
            
            val_start = match.end()
            val_end = matches[idx+1].start() if idx + 1 < len(matches) else len(text)
            val_interval_text = text[val_start:val_end]
            
            sep_match = re.match(r"^(\s*[:\-\/‐‑‒–—\s]+\s*)", val_interval_text)
            if sep_match:
                separator = sep_match.group(1)
                remaining_val_text = val_interval_text[len(separator):]
            else:
                separator = ""
                remaining_val_text = val_interval_text
                
            words = remaining_val_text.split()
            keep_count = 0
            
            for w in words:
                w_clean = w.strip("?:,;.-()/\\")
                w_clean_lower = w_clean.lower()
                
                if w_clean_lower in KEYWORDS:
                    break
                if is_name and any(c.isdigit() for c in w):
                    break
                if keep_count >= max_words:
                    break
                keep_count += 1
                
            if keep_count == 0:
                if words:
                    first_word = words[0]
                    word_start = remaining_val_text.find(first_word)
                    rest = remaining_val_text[word_start + len(first_word):]
                    result_parts.append(f"{label_text}{separator}{MASK}{rest}")
                else:
                    result_parts.append(f"{label_text}{separator}{MASK}")
            else:
                pattern = r"\s+".join([re.escape(w) for w in words[:keep_count]])
                w_match = re.search(pattern, remaining_val_text)
                if w_match:
                    end_of_kept = w_match.end()
                    rest_of_text = remaining_val_text[end_of_kept:]
                else:
                    rest_of_text = ""
                    
                result_parts.append(f"{label_text}{separator}{MASK}{rest_of_text}")
                
            last_idx = val_end

        if last_idx < len(text):
            result_parts.append(text[last_idx:])
            
        final_text = "".join(result_parts)
        
        final_text = re.sub(email_pattern, MASK, final_text)
        final_text = re.sub(tc_pattern, MASK, final_text)
        final_text = re.sub(phone_pattern, MASK, final_text)
        
        return final_text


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
                    return self._clean_pii(native_text)
                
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
            cleaned_text = self.clean_text(full_text)
            return self._clean_pii(cleaned_text)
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

