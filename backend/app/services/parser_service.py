from pathlib import Path

import fitz


def extract_text_from_pdf(pdf_path: str) -> str:
    """Extract text from a PDF and close the document reliably."""
    with fitz.open(Path(pdf_path)) as document:
        if document.is_encrypted:
            raise ValueError("Password-protected PDFs are not supported.")
        return "\n".join(page.get_text() for page in document)
