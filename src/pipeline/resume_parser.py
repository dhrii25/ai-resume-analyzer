from io import BytesIO
from pathlib import Path
from typing import IO, Optional

import docx
import pdfplumber


def extract_text_from_resume(resume_file: IO[bytes], filename: Optional[str] = None) -> str:
    resume_file.seek(0)
    file_bytes = resume_file.read()
    if not file_bytes:
        return ""

    extension = Path(filename or "resume").suffix.lower()
    if extension == ".pdf":
        with pdfplumber.open(BytesIO(file_bytes)) as pdf:
            text_pages = [page.extract_text() or "" for page in pdf.pages]
        return "\n\n".join(text_pages).strip()

    if extension == ".docx":
        document = docx.Document(BytesIO(file_bytes))
        return "\n\n".join(p.text for p in document.paragraphs).strip()

    raise ValueError(f"Unsupported resume format: {extension}")
