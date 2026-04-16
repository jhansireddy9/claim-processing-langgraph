# import fitz  # PyMuPDF

# def extract_pages(file_bytes):
#     doc = fitz.open(stream=file_bytes, filetype="pdf")
#     return [page.get_text() for page in doc]

import fitz
import pytesseract
from PIL import Image
import io

# 🔥 Windows path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_pages(file_bytes):
    doc = fitz.open(stream=file_bytes, filetype="pdf")
    pages = []

    for page in doc:
        pix = page.get_pixmap()
        img_bytes = pix.tobytes("png")

        image = Image.open(io.BytesIO(img_bytes))

        text = pytesseract.image_to_string(image, config='--psm 6')

        pages.append(text)

    return pages