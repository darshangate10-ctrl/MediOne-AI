import os
from dotenv import load_dotenv
from groq import Groq

# Load .env from backend directory or project root
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)

load_dotenv(os.path.join(root_dir, ".env"))
load_dotenv(os.path.join(current_dir, ".env"))
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError(
        "GROQ_API_KEY is not set. Please add GROQ_API_KEY to your .env file."
    )

client = Groq(api_key=api_key)

# Allow model override via GROQ_MODEL, defaulting to openai/gpt-oss-120b
DEFAULT_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")


def generate_summary(report_text, model=None):
    selected_model = model or DEFAULT_MODEL

    prompt = f"""
You are a healthcare report explanation assistant.

Your job is to explain a laboratory report
in simple language for a patient.

IMPORTANT RULES:

1. Do not diagnose any disease.
2. Do not prescribe medicines.
3. Do not invent information.
4. Use the values and reference ranges found
   in the supplied report.
5. Identify values that appear high or low
   only when the report provides a reference range.
6. Explain medical terminology in simple language.
7. If information is unclear, say that it is unclear.
8. Encourage the patient to discuss abnormal findings
   with a qualified healthcare professional.
9. This is an educational explanation, not a diagnosis.

Return the response in this structure:

SUMMARY:
A short simple summary.

RESULTS:
For each important test:
- Test name
- Value
- Unit
- Status
- Simple explanation

IMPORTANT NOTES:
List important points.

DISCLAIMER:
AI-generated educational explanation.
Not a medical diagnosis.

LAB REPORT:
{report_text}
"""

    response = client.chat.completions.create(
        model=selected_model,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content
