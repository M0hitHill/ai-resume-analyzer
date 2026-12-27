import fitz


def extract_text_from_pdf(pdf_path: str) -> str:
    """Extract text from a PDF file. Scanned image-only PDFs need OCR support."""
    try:
        with fitz.open(pdf_path) as document:
            if document.is_encrypted:
                raise ValueError("Password-protected PDFs are not supported.")
            text = "\n".join(page.get_text("text") for page in document).strip()
    except fitz.FileDataError as exc:
        raise ValueError("The uploaded PDF could not be read.") from exc

    if not text:
        raise ValueError(
            "No selectable text was found. Scanned PDFs require OCR and are not supported yet."
        )
    return text
