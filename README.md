# MediOne – AI Lab Report Analyzer

FastAPI application for extracting text from laboratory reports and generating patient-friendly explanations using Groq AI.

## Requirements

- Python 3.11 or 3.12 recommended
- A Groq API key
- Tesseract OCR installed separately on Windows if image OCR is required

## Setup (Windows PowerShell)

```powershell
# Create and activate a virtual environment
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install dependencies
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

# Create your local environment file
Copy-Item .env.example .env
```

Open `.env` and replace the placeholder with your NEW Groq API key.

## Run

From the project root (the folder containing `backend`):

```powershell
python -m uvicorn backend.main:app --reload
```

Then open:

- `http://127.0.0.1:8000`
- `http://127.0.0.1:8000/docs` (if FastAPI docs are enabled)

## OCR on Windows

`pytesseract` is only a Python wrapper. Install the Tesseract OCR application separately, then confirm it is available:

```powershell
tesseract --version
```

If Windows cannot find `tesseract`, add its installation directory to PATH or configure the executable path in the application. The actual code must handle this configuration.

## Security

- The `.env` file contains secrets and must never be committed or uploaded.
- `.env.example` contains only a placeholder.
- If an API key has been shared, revoke it and create a new one.
- Do not log API keys or return them from API endpoints.

## Important

This support pack only updates project setup and security guidance. It does not include or validate the application's Python source code. Upload the complete project folder (especially `backend/` and any frontend folder) for a code-level review.
