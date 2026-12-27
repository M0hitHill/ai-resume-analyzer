import json
import logging

from fastapi import APIRouter, File, Form, HTTPException, UploadFile

from backend.app.services.resume_service import analyze_resume_service

router = APIRouter()
logger = logging.getLogger(__name__)

MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MiB


@router.post("/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(..., min_length=20, max_length=10_000),
):
    filename = resume.filename or ""
    if not filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Please upload a PDF file.")

    content = await resume.read(MAX_FILE_SIZE + 1)
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="The PDF must be 5 MiB or smaller.")

    if not content.startswith(b"%PDF-"):
        raise HTTPException(status_code=400, detail="The uploaded file does not appear to be a valid PDF.")

    await resume.seek(0)

    try:
        raw_result = await analyze_resume_service(resume, job_description)
        result = json.loads(raw_result)
        if not isinstance(result, dict):
            raise ValueError("AI response must be a JSON object")
        return result
    except json.JSONDecodeError:
        logger.exception("AI service returned invalid JSON")
        raise HTTPException(status_code=502, detail="The analysis service returned an invalid response. Please try again.")
    except HTTPException:
        raise
    except Exception:
        logger.exception("Resume analysis failed")
        raise HTTPException(status_code=500, detail="Resume analysis failed. Please try again later.")
