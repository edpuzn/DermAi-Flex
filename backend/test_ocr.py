import sys
sys.path.append('.')
import fitz
from app.ocr.engine import ocr_engine

def test_ocr_pii_masking():
    print("Creating dummy PDF with patient PII...")
    doc = fitz.open()
    page = doc.new_page()
    
    # Insert some text with PII (use insert_textbox to wrap text)
    pii_text = (
        "Hasta Adı: John Doe, TC No: 99887766554. "
        "Doğum Tarihi: 15.08.1992. "
        "Klinik Bulgular: Hastanın kolunda eritemli lezyon gözlendi. "
        "Telefon: +90 555 123 45 67, E-mail: john.doe@hospital.com. "
        "WBC: 6.2 (Normal: 4.0 - 10.0), RBC: 4.5."
    )
    # Define a rectangle for wrapping text
    rect = fitz.Rect(50, 50, 550, 550)
    page.insert_textbox(rect, pii_text)
    pdf_bytes = doc.write()
    doc.close()
    
    print("Dummy PDF created. Size:", len(pdf_bytes), "bytes.")
    print("Running OCREngine text extraction & sanitization...")
    
    try:
        extracted = ocr_engine.extract_text(pdf_bytes)
        print("\n--- Original PII Text ---")
        print(pii_text)
        print("\n--- Extracted & Sanitized Text ---")
        print(extracted)
        print("----------------------------------")
        
        # Assert that personal details are masked
        assert "John Doe" not in extracted, "❌ FAILED: Patient Name not masked!"
        assert "99887766554" not in extracted, "❌ FAILED: TC No not masked!"
        assert "15.08.1992" not in extracted, "❌ FAILED: Birth Date not masked!"
        assert "555 123 45 67" not in extracted, "❌ FAILED: Phone not masked!"
        assert "john.doe@hospital.com" not in extracted, "❌ FAILED: Email not masked!"
        
        # Assert that clinical info and formatting are kept
        assert "WBC: 6.2" in extracted, "❌ FAILED: Clinical values lost or corrupted!"
        assert "RBC: 4.5" in extracted, "❌ FAILED: RBC values lost or corrupted!"
        
        print("🎉 SUCCESS: All PII successfully masked and clinical findings preserved!")
    except Exception as e:
        print("❌ OCR Extraction / Masking verification failed:", e)
        sys.exit(1)

if __name__ == "__main__":
    test_ocr_pii_masking()
