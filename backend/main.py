import os
import sys
import shutil
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

# Support running directly as script (python backend/main.py) or as package (uvicorn backend.main:app)
try:
    from .report_processor import process_report
    from .groq_service import generate_summary
except (ImportError, ValueError):
    from report_processor import process_report
    from groq_service import generate_summary

app = FastAPI(title="MediOne Lab Report API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(BASE_DIR)
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.post("/analyze-report")
async def analyze_report(file: UploadFile = File(...)):

    allowed_types = [
        "application/pdf",
        "image/jpeg",
        "image/png"
    ]

    if file.content_type not in allowed_types:
        return {
            "success": False,
            "message": "Only PDF, JPG and PNG files are allowed."
        }

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text from file
    try:
        extracted_text = process_report(
            file_path,
            file.content_type
        )
    except Exception as e:
        return {
            "success": False,
            "message": f"Failed to extract text: {str(e)}"
        }

    if not extracted_text or not extracted_text.strip():
        return {
            "success": False,
            "message": "Could not extract text from the report. The file may be empty or unreadable."
        }

    if extracted_text.startswith("Error:"):
        return {
            "success": False,
            "message": extracted_text
        }

    # Send extracted text to Groq LLM
    try:
        ai_result = generate_summary(extracted_text)
    except Exception as e:
        return {
            "success": False,
            "message": f"AI summary generation failed: {str(e)}"
        }

    return {
        "success": True,
        "filename": file.filename,
        "extracted_text": extracted_text,
        "ai_summary": ai_result
    }


# Mount frontend UI so opening http://127.0.0.1:8000 serves the webpage directly
FRONTEND_DIR = os.path.join(PROJECT_ROOT, "frontend")
if os.path.exists(FRONTEND_DIR):
    app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")
else:
    @app.get("/")
    def home():
        return {"message": "MediOne Lab Report API is running"}


if __name__ == "__main__":
    import uvicorn
    # Add BASE_DIR to sys.path so uvicorn can find 'main:app'
    if BASE_DIR not in sys.path:
        sys.path.insert(0, BASE_DIR)
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
