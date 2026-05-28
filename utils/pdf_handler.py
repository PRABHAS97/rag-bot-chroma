from pypdf import PdfReader
from typing import List


def _simple_split_text(text: str, chunk_size: int = 1000, chunk_overlap: int = 200) -> List[str]:
    """Split `text` into chunks of `chunk_size` with `chunk_overlap` characters.
    This lightweight replacement avoids heavy langchain dependencies.
    """
    chunks: List[str] = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - chunk_overlap
    return chunks


def get_pdf_text(uploaded_files):
  """
  Extracts text from all pages of uploaded PDF files.

  Example:
  - Page 1: "Hello from page one."
  - Page 2: "This is page two."
  - Result: "Hello from page one.This is page two."
  """
  text = ""
  for file in uploaded_files:
    reader = PdfReader(file)
    for page in reader.pages:
      text += page.extract_text() or ""
  return text

def get_text_chunks(text):
  """
  Splits large text into overlapping chunks for LLM context.

  Example:
  If text = "abcdefg", chunk_size=4, overlap=2:
  - ["abcd", "cdef", "efg"]
  """
  """Split text into chunks using simple splitter."""
  return _simple_split_text(text, chunk_size=5000, chunk_overlap=500)
