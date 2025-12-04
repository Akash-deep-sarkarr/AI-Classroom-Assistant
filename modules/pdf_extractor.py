"""
PDF Text Extraction and Cleaning Module
Handles PDF to text conversion, cleaning, and chunking for RAG
"""

import PyPDF2
import re
from typing import List, Tuple


def extract_text_from_pdf(pdf_file) -> str:
    """Extract text from PDF file.

    Args:
        pdf_file: Path to the PDF file or Streamlit UploadedFile object

    Returns:
        Extracted text from all pages
    """
    text = ""
    try:
        # Handle both file paths and Streamlit UploadedFile objects
        if isinstance(pdf_file, str):
            # File path
            with open(pdf_file, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    extracted = page.extract_text()
                    if extracted:
                        text += extracted
                    text += "\n"
        else:
            # Streamlit UploadedFile object
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            for page_num in range(len(pdf_reader.pages)):
                page = pdf_reader.pages[page_num]
                extracted = page.extract_text()
                if extracted:
                    text += extracted
                text += "\n"
    except Exception as e:
        raise Exception(f"Error reading PDF: {e}")

    return text


def clean_text(text: str) -> str:
    """Clean extracted text by removing unwanted content.

    Args:
        text: Raw extracted text

    Returns:
        Cleaned text
    """
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)

    # Remove page numbers (usually at start/end of lines)
    text = re.sub(r'^Page\s+\d+', '', text, flags=re.MULTILINE)

    # Remove common header/footer patterns
    text = re.sub(r'©.*?\d{4}', '', text)  # Copyright notices
    text = re.sub(r'http\S+', '', text)    # URLs

    # Fix common OCR errors
    text = text.replace('ﬁ', 'fi')
    text = text.replace('ﬂ', 'fl')

    return text.strip()


def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 100) -> List[str]:
    """Split text into overlapping chunks for embeddings.

    Args:
        text: Text to chunk
        chunk_size: Size of each chunk in characters
        overlap: Overlap between chunks in characters

    Returns:
        List of text chunks
    """
    chunks = []
    step = chunk_size - overlap

    for i in range(0, len(text), step):
        chunk = text[i:i + chunk_size]
        if len(chunk.strip()) > 0:
            chunks.append(chunk)

    return chunks


def extract_and_process_pdf(pdf_path: str, chunk_size: int = 1000) -> Tuple[str, List[str]]:
    """Extract, clean, and chunk PDF in one step.

    Args:
        pdf_path: Path to PDF file
        chunk_size: Size of chunks for embedding

    Returns:
        Tuple of (full_text, list_of_chunks)
    """
    # Extract text from PDF
    raw_text = extract_text_from_pdf(pdf_path)

    # Clean the text
    cleaned_text = clean_text(raw_text)

    # Chunk the text
    chunks = chunk_text(cleaned_text, chunk_size=chunk_size)

    return cleaned_text, chunks


def get_chapter_summary(text: str, max_length: int = 500) -> str:
    """Get a brief summary of the chapter by extracting key sentences.

    Args:
        text: Chapter text
        max_length: Maximum length of summary

    Returns:
        Chapter summary
    """
    # Split into sentences
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 20]

    # Take first few sentences as summary
    summary = ". ".join(sentences[:5]) + "."

    if len(summary) > max_length:
        summary = summary[:max_length] + "..."

    return summary

