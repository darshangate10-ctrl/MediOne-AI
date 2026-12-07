import fitz
import pytesseract
from PIL import Image


def clean_text(text):
    lines = text.splitlines()
    cleaned_lines = []

    for line in lines:
        line = line.strip()
        if line:
            cleaned_lines.append(line)

    return "\n".join(cleaned_lines)


def extract_pdf_text(file_path):
    try:
        document = fitz.open(file_path)
        text = ""

        for page in document:
            text += page.get_text()

        document.close()
        return clean_text(text)
    except Exception as e:
        return f"Error reading PDF: {str(e)}"


def extract_image_text(file_path):
    try:
        image = Image.open(file_path)
        text = pytesseract.image_to_string(image)
        return clean_text(text)
    except pytesseract.TesseractNotFoundError:
        return (
            "Error: Tesseract OCR is not installed or not configured in your system PATH. "
            "To process image files (JPG/PNG), please install Tesseract OCR "
            "(e.g., via 'winget install UB-Mannheim.TesseractOCR'), or upload a PDF report instead."
        )
    except Exception as e:
        return f"Error reading image: {str(e)}"


def process_report(file_path, content_type):
    if content_type == "application/pdf":
        return extract_pdf_text(file_path)

    elif content_type in ["image/jpeg", "image/png"]:
        return extract_image_text(file_path)

    return ""
