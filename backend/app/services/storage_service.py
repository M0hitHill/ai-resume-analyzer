from pathlib import Path
from uuid import uuid4

PROJECT_ROOT = Path(__file__).resolve().parents[3]
UPLOAD_DIR = PROJECT_ROOT / "uploads"


def store_file_content(file_content: bytes) -> str:
    """Store uploaded content using a generated filename."""
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    file_path = UPLOAD_DIR / f"{uuid4().hex}.pdf"
    file_path.write_bytes(file_content)
    return str(file_path)
