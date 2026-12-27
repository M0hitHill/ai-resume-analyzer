from pathlib import Path
from tempfile import NamedTemporaryFile


def store_file_content(file_content: bytes) -> str:
    """Write an uploaded PDF to a unique temporary file and return its path."""
    with NamedTemporaryFile(
        mode="wb",
        suffix=".pdf",
        prefix="resumeiq-",
        delete=False,
    ) as temporary_file:
        temporary_file.write(file_content)
        return temporary_file.name


def remove_temporary_file(file_path: str) -> None:
    """Remove a temporary upload after processing."""
    Path(file_path).unlink(missing_ok=True)
