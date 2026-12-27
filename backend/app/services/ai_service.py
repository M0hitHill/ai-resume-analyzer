import json
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()


def analyze_resume_with_ai(prompt: str) -> dict:
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Google Gemini API key is not configured. Set GOOGLE_API_KEY in backend/.env."
        )

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
        contents=prompt,
    )

    response_text = (response.text or "").strip()
    # Some model responses wrap JSON in Markdown fences.
    if response_text.startswith("```"):
        response_text = response_text.removeprefix("```json").removeprefix("```")
        response_text = response_text.removesuffix("```").strip()

    try:
        result = json.loads(response_text)
    except json.JSONDecodeError as exc:
        raise ValueError("The AI service returned an invalid analysis. Please retry.") from exc

    if not isinstance(result, dict):
        raise ValueError("The AI service returned an unexpected response format.")
    return result
