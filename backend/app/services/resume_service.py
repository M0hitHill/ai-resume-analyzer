from pathlib import Path

from backend.app.prompts.ats_prompt import ATS_PROMPT
from backend.app.services.ai_service import analyze_resume_with_ai
from backend.app.services.parser_service import extract_text_from_pdf
from backend.app.services.storage_service import store_file_content


async def analyze_resume_service(resume, job_description: str):
    file_content = await resume.read()
    saved_path = store_file_content(file_content)

    try:
        resume_text = extract_text_from_pdf(saved_path)
        if not resume_text.strip():
            raise ValueError("The uploaded PDF contains no extractable text.")

        final_prompt = (
            ATS_PROMPT
            .replace("<<RESUME_TEXT>>", resume_text)
            .replace("<<JOB_DESCRIPTION>>", job_description)
        )
        return analyze_resume_with_ai(final_prompt)
    finally:
        Path(saved_path).unlink(missing_ok=True)
