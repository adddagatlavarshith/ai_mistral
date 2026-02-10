import pytesseract
from PIL import Image
import os

# Ensure the path is set correctly (this should be already set in ocr.py if we were importing it)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def test_tesseract():
    print(f"Testing Tesseract at: {pytesseract.pytesseract.tesseract_cmd}")
    try:
        version = pytesseract.get_tesseract_version()
        print(f"Tesseract version: {version}")
        print("Tesseract is found and working correctly.")
        
        # Test importing from ocr.py
        from ocr import ocr_pytesseract
        print("Successfully imported ocr_pytesseract from ocr.py")
        
    except Exception as e:
        print(f"Tesseract failed: {e}")

if __name__ == "__main__":
    test_tesseract()
