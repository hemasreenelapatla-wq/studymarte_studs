backend/pdf_processor.py                                                                               # backend/pdf_processor.py
"""
PDF extraction and chunking utilities.
Uses PyMuPDF (fitz) for robust PDF text extraction.
"""

import fitz  # PyMuPDF
from typing import List, Iterable


def extract_text(pdf_file) -> str:
    """
    Extract plain text from an openable PDF file-like object.
    Accepts a file-like object (e.g., Streamlit UploadedFile or open('file','rb')).
    Returns concatenated text of all pages.
    """
    # If pdf_file is a path string, open it directly
    if isinstance(pdf_file, str):
        doc = fitz.open(pdf_file)
    else:
        # assume file-like; rewind to start
        try:
            pdf_file.seek(0)
        except Exception:
            pass
        doc = fitz.open(stream=pdf_file.read(), filetype="pdf")

    text_parts = []
    for page in doc:
        try:
            page_text = page.get_text()
        except Exception:
            page_text = ""
        if page_text:
            text_parts.append(page_text)
    doc.close()
    return "\n".join(text_parts)


def chunk_text(text: str, chunk_size: int = 400, overlap: int = 50) -> List[str]:
    """
    Split a long text into chunks of approximately chunk_size words with overlap words overlap.
    Returns a list of string chunks.
    """
    if not text:
        return []

    words = text.split()
    chunks = []
    start = 0
    n = len(words)
    while start < n:
        end = min(start + chunk_size, n)
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        if end >= n:
            break
        start = max(0, end - overlap)
    return chunks


def chunk_multiple_texts(texts: Iterable[str], chunk_size: int = 400, overlap: int = 50) -> List[str]:
    """
    Accepts an iterable of text strings (e.g., texts from multiple PDFs) and returns all chunks.
    """
    all_chunks = []
    for t in texts:
        all_chunks.extend(chunk_text(t, chunk_size=chunk_size, overlap=overlap))
    return all_chunks