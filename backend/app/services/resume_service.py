from .ai_service import analyze_resume_with_ai
from .parser_service import extract_text_from_pdf
from .storage_service import remove_temporary_file, store_file_content
from ..prompts.ats_prompt import ATS_PROMPT


async def analyze_resume_service(resume_content: bytes, job_description: str) -> dict:
    temporary_path = store_file_content(resume_content)
    try:
        resume_text = extract_text_from_pdf(temporary_path)
        prompt = (
            ATS_PROMPT.replace("<<RESUME_TEXT>>", resume_text)
            .replace("<<JOB_DESCRIPTION>>", job_description)
        )
        return analyze_resume_with_ai(prompt)
    finally:
        remove_temporary_file(temporary_path)
