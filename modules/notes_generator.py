"""
Lecture Notes Generator Module
Converts chapters into structured teacher-friendly lecture notes
"""

from modules.llama_model import generate_llm_response
from modules.vectorstore import retrieve_relevant_chunks
from typing import Dict, List


def generate_lecture_notes(content: str, document_length: str = "medium") -> str:
    """Generate comprehensive lecture notes from chapter content.

    Args:
        content: Chapter text
        document_length: "short", "medium", or "detailed"

    Returns:
        Formatted lecture notes
    """

    # Truncate to fit context window
    max_chars = 3000 if document_length == "short" else 4000
    if len(content) > max_chars:
        content = content[:max_chars] + "\n[... content truncated ...]"

    if document_length == "short":
        instruction = """Generate SHORT lecture notes (200-300 words) with:
- Overview (2-3 sentences)
- 3-4 Key Concepts (bullet points)
- Learning Outcomes (3-4 points)"""
    elif document_length == "detailed":
        instruction = """Generate DETAILED lecture notes (500+ words) with:
- Overview (1 paragraph)
- Learning Outcomes (5-6 points)
- Key Concepts with explanations (5-7 main concepts)
- Important Definitions (3-5 terms)
- Real-world Applications (2-3 examples)"""
    else:  # medium
        instruction = """Generate MEDIUM lecture notes (300-400 words) with:
- Overview (2-3 sentences)
- Learning Outcomes (4-5 points)
- Key Concepts (4-5 concepts with brief explanation)
- Important Definitions (3-4 terms)"""

    prompt = f"""
You are an expert educator creating lesson materials for teachers.

{instruction}

Chapter Content:
{content}

Generate the lecture notes in a clear, structured format suitable for classroom teaching.
"""

    notes = generate_llm_response(prompt, max_tokens=1500, temperature=0.6)
    return notes


def generate_learning_outcomes(content: str, count: int = 5) -> List[str]:
    """Generate learning outcomes (Bloom's taxonomy style).

    Args:
        content: Chapter content
        count: Number of outcomes to generate

    Returns:
        List of learning outcomes
    """
    max_chars = 2500
    if len(content) > max_chars:
        content = content[:max_chars] + "\n[... content truncated ...]"

    prompt = f"""
Generate {count} specific, measurable learning outcomes for this chapter using Bloom's taxonomy.
Format each outcome as: "Students will be able to [action verb] [learning objective]"

Chapter:
{content}

Outcomes:
"""

    response = generate_llm_response(prompt, max_tokens=600, temperature=0.6)

    # Parse outcomes
    outcomes = []
    for line in response.split('\n'):
        if line.strip() and ('Students will' in line or 'The student' in line):
            outcomes.append(line.strip().lstrip('0123456789.- '))

    return outcomes[:count]


def generate_key_concepts(content: str, count: int = 5) -> Dict[str, str]:
    """Extract and explain key concepts from content.

    Args:
        content: Chapter content
        count: Number of concepts to extract

    Returns:
        Dictionary of concepts and explanations
    """
    max_chars = 3000
    if len(content) > max_chars:
        content = content[:max_chars] + "\n[... content truncated ...]"

    prompt = f"""
Identify the {count} most important concepts from this chapter and provide concise explanations.
Format: List each concept as: "Concept Name: Explanation (1-2 sentences)"

Chapter:
{content}

Key Concepts:
"""

    response = generate_llm_response(prompt, max_tokens=800, temperature=0.6)

    # Parse concepts
    concepts = {}
    for line in response.split('\n'):
        if ':' in line:
            parts = line.split(':', 1)
            if len(parts) == 2:
                concept = parts[0].strip().lstrip('0123456789.- ')
                explanation = parts[1].strip()
                if concept and explanation:
                    concepts[concept] = explanation

    return concepts


def generate_definitions(content: str, count: int = 5) -> Dict[str, str]:
    """Generate important term definitions.

    Args:
        content: Chapter content
        count: Number of terms to define

    Returns:
        Dictionary of terms and definitions
    """
    max_chars = 2500
    if len(content) > max_chars:
        content = content[:max_chars] + "\n[... content truncated ...]"

    prompt = f"""
Identify and define {count} important terms from this chapter.
Format each as: "Term: Definition"

Chapter:
{content}

Definitions:
"""

    response = generate_llm_response(prompt, max_tokens=600, temperature=0.5)

    # Parse definitions
    definitions = {}
    for line in response.split('\n'):
        if ':' in line:
            parts = line.split(':', 1)
            if len(parts) == 2:
                term = parts[0].strip().lstrip('0123456789.- ')
                definition = parts[1].strip()
                if term and definition:
                    definitions[term] = definition

    return definitions


def generate_summary(content: str, style: str = "concise") -> str:
    """Generate chapter summary.

    Args:
        content: Chapter content
        style: "concise", "detailed", or "points"

    Returns:
        Summary text
    """
    max_chars = 3500
    if len(content) > max_chars:
        content = content[:max_chars] + "\n[... content truncated ...]"

    if style == "concise":
        instruction = "Write a concise summary in 2-3 paragraphs"
    elif style == "detailed":
        instruction = "Write a detailed summary in 5-6 paragraphs with subheadings"
    else:  # points
        instruction = "Write a summary as 8-10 key bullet points"

    prompt = f"""
{instruction} of the following chapter:

{content}

Summary:
"""

    return generate_llm_response(prompt, max_tokens=1200, temperature=0.6)

