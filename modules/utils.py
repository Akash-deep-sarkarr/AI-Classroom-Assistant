"""
Utility Functions Module
Common utility functions for text processing and file handling
"""

import os
import re
from typing import List, Tuple


def clean_text(text: str) -> str:
    """Clean text by removing extra whitespace and special characters.

    Args:
        text: Raw text

    Returns:
        Cleaned text
    """
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)

    # Remove special characters but keep punctuation
    text = re.sub(r'[^\w\s.,!?;:\'"()\-]', '', text)

    return text.strip()


def extract_sentences(text: str, min_length: int = 20) -> List[str]:
    """Extract sentences from text.

    Args:
        text: Input text
        min_length: Minimum sentence length

    Returns:
        List of sentences
    """
    # Split by common sentence endings
    sentences = re.split(r'[.!?]+', text)

    # Clean and filter
    sentences = [
        s.strip() for s in sentences
        if s.strip() and len(s.strip()) >= min_length
    ]

    return sentences


def extract_paragraphs(text: str, min_length: int = 50) -> List[str]:
    """Extract paragraphs from text.

    Args:
        text: Input text
        min_length: Minimum paragraph length

    Returns:
        List of paragraphs
    """
    # Split by double newlines
    paragraphs = text.split('\n\n')

    # Clean and filter
    paragraphs = [
        p.strip() for p in paragraphs
        if p.strip() and len(p.strip()) >= min_length
    ]

    return paragraphs


def truncate_text(text: str, max_length: int, suffix: str = "...") -> str:
    """Truncate text to maximum length.

    Args:
        text: Input text
        max_length: Maximum length
        suffix: Suffix to add if truncated

    Returns:
        Truncated text
    """
    if len(text) <= max_length:
        return text

    return text[:max_length - len(suffix)] + suffix


def get_text_statistics(text: str) -> dict:
    """Get statistics about text.

    Args:
        text: Input text

    Returns:
        Dictionary with text statistics
    """
    words = text.split()
    sentences = extract_sentences(text)
    paragraphs = extract_paragraphs(text)

    return {
        'total_characters': len(text),
        'total_words': len(words),
        'total_sentences': len(sentences),
        'total_paragraphs': len(paragraphs),
        'avg_word_length': sum(len(w) for w in words) / len(words) if words else 0,
        'avg_sentence_length': len(words) / len(sentences) if sentences else 0,
    }


def create_directory_if_not_exists(directory: str) -> bool:
    """Create directory if it doesn't exist.

    Args:
        directory: Directory path

    Returns:
        True if created or exists, False otherwise
    """
    try:
        os.makedirs(directory, exist_ok=True)
        return True
    except Exception as e:
        print(f"Error creating directory: {e}")
        return False


def save_text_file(content: str, filepath: str) -> bool:
    """Save text content to file.

    Args:
        content: Text content
        filepath: File path

    Returns:
        True if successful, False otherwise
    """
    try:
        # Create directory if needed
        directory = os.path.dirname(filepath)
        if directory:
            create_directory_if_not_exists(directory)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    except Exception as e:
        print(f"Error saving file: {e}")
        return False


def read_text_file(filepath: str) -> str:
    """Read text from file.

    Args:
        filepath: File path

    Returns:
        File content
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        return ""


def format_text_for_display(text: str, max_lines: int = None) -> str:
    """Format text for display in UI.

    Args:
        text: Input text
        max_lines: Maximum lines to display

    Returns:
        Formatted text
    """
    lines = text.split('\n')

    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        lines.append("... [truncated]")

    return '\n'.join(lines)


def highlight_key_terms(text: str, terms: List[str]) -> str:
    """Add markdown highlighting to key terms.

    Args:
        text: Input text
        terms: List of terms to highlight

    Returns:
        Text with highlighted terms
    """
    result = text
    for term in terms:
        # Case-insensitive replacement with markdown bold
        pattern = re.compile(re.escape(term), re.IGNORECASE)
        result = pattern.sub(f"**{term}**", result)

    return result


def generate_slug(text: str, max_length: int = 50) -> str:
    """Generate a URL-friendly slug from text.

    Args:
        text: Input text
        max_length: Maximum slug length

    Returns:
        URL slug
    """
    # Convert to lowercase and remove special characters
    slug = re.sub(r'[^\w\s-]', '', text.lower())

    # Replace spaces with hyphens
    slug = re.sub(r'-+', '-', slug.replace(' ', '-'))

    # Remove leading/trailing hyphens
    slug = slug.strip('-')

    return slug[:max_length]


def count_tokens_estimate(text: str) -> int:
    """Estimate token count (rough approximation).

    Args:
        text: Input text

    Returns:
        Estimated token count
    """
    # Rough estimate: 1 token ≈ 4 characters
    return len(text) // 4


def split_into_pages(text: str, words_per_page: int = 250) -> List[str]:
    """Split text into pages based on word count.

    Args:
        text: Input text
        words_per_page: Words per page

    Returns:
        List of text pages
    """
    words = text.split()
    pages = []
    current_page = []

    for word in words:
        current_page.append(word)
        if len(current_page) >= words_per_page:
            pages.append(' '.join(current_page))
            current_page = []

    if current_page:
        pages.append(' '.join(current_page))

    return pages


def compare_texts(text1: str, text2: str) -> dict:
    """Compare two texts and return statistics.

    Args:
        text1: First text
        text2: Second text

    Returns:
        Dictionary with comparison statistics
    """
    return {
        'text1_length': len(text1),
        'text2_length': len(text2),
        'text1_words': len(text1.split()),
        'text2_words': len(text2.split()),
        'similarity': len(set(text1.split()) & set(text2.split())) / max(len(set(text1.split())), len(set(text2.split()))) if text1 and text2 else 0
    }

