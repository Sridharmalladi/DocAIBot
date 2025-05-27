from pathlib import Path
import fitz  # PyMuPDF
from docx import Document
import pandas as pd
from typing import List
import magic  # python-magic for file type detection

def parse_file(file_path: str) -> str:
    """Parse different file types and return their content as text."""
    file_path = Path(file_path)
    mime = magic.Magic(mime=True)
    file_type = mime.from_file(str(file_path))
    
    if file_type == "application/pdf":
        return _parse_pdf(file_path)
    elif file_type in ["application/vnd.openxmlformats-officedocument.wordprocessingml.document", "application/msword"]:
        return _parse_docx(file_path)
    elif file_type == "text/plain":
        return _parse_txt(file_path)
    elif file_type in ["text/csv", "application/csv"]:
        return _parse_csv(file_path)
    else:
        raise ValueError(f"Unsupported file type: {file_type}")

def _parse_pdf(file_path: Path) -> str:
    """Extract text from PDF file."""
    doc = fitz.open(file_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def _parse_docx(file_path: Path) -> str:
    """Extract text from DOCX file."""
    doc = Document(file_path)
    return "\n".join([paragraph.text for paragraph in doc.paragraphs])

def _parse_txt(file_path: Path) -> str:
    """Read text from TXT file."""
    return file_path.read_text(encoding="utf-8")

def _parse_csv(file_path: Path) -> str:
    """Convert CSV to text representation."""
    df = pd.read_csv(file_path)
    return df.to_string()