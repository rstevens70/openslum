from pypdf import PdfReader
from pathlib import Path
from typing import Optional
import re

def extract_text(pdf_path: str | Path) -> str:
    """Extract text from PDF using pypdf. Returns UTF-8 clean text."""
    reader = PdfReader(str(pdf_path))
    text_parts = []
    for page in reader.pages:
        t = page.extract_text() or ""
        text_parts.append(t)
    full = "\n".join(text_parts).strip()
    # Basic cleaning
    full = re.sub(r"\s+", " ", full)
    return full[:500000]  # safety cap
