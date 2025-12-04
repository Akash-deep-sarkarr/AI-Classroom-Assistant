"""
Homework and Worksheet Generator Module
Creates homework sets with mixed difficulty levels
"""

import re
from typing import List, Dict
from modules.llama_model import generate_llm_response


def generate_homework_set(
    content: str,
    total_questions: int = 15,
    easy_ratio: float = 0.33,
    medium_ratio: float = 0.33,
    hard_ratio: float = 0.34
) -> Dict[str, List]:
    """Generate a homework set with mixed difficulty levels.

    Args:
        content: Chapter content
        total_questions: Total number of questions
        easy_ratio: Proportion of easy questions (0-1)
        medium_ratio: Proportion of medium questions (0-1)
        hard_ratio: Proportion of hard questions (0-1)

    Returns:
        Dictionary with homework structured by difficulty
    """
    max_chars = 4000
    if len(content) > max_chars:
        content = content[:max_chars] + "\n[... content truncated ...]"

    easy_count = int(total_questions * easy_ratio)
    medium_count = int(total_questions * medium_ratio)
    hard_count = int(total_questions * hard_ratio)

    homework = {
        "easy": [],
        "medium": [],
        "hard": [],
        "total": total_questions
    }

    # Generate easy questions
    if easy_count > 0:
        easy_prompt = f"""
Generate {easy_count} EASY homework questions suitable for basic understanding.
Questions should be straightforward and directly from the chapter.

Format each as:
Q1: Simple question?
Answer: Expected answer

Chapter:
{content}

Easy Questions:
"""
        easy_response = generate_llm_response(easy_prompt, max_tokens=800, temperature=0.6)
        homework["easy"] = parse_homework_questions(easy_response)[:easy_count]

    # Generate medium questions
    if medium_count > 0:
        medium_prompt = f"""
Generate {medium_count} MEDIUM difficulty homework questions requiring understanding and application.
Questions should require connecting concepts.

Format each as:
Q1: Question requiring explanation?
Answer: Expected answer (2-3 sentences)

Chapter:
{content}

Medium Questions:
"""
        medium_response = generate_llm_response(medium_prompt, max_tokens=1000, temperature=0.6)
        homework["medium"] = parse_homework_questions(medium_response)[:medium_count]

    # Generate hard questions
    if hard_count > 0:
        hard_prompt = f"""
Generate {hard_count} HARD homework questions requiring critical thinking, analysis, or application.
These should challenge students to think deeply about the topic.

Format each as:
Q1: Challenging question?
Answer: Expected answer outline

Chapter:
{content}

Hard Questions:
"""
        hard_response = generate_llm_response(hard_prompt, max_tokens=1200, temperature=0.7)
        homework["hard"] = parse_homework_questions(hard_response)[:hard_count]

    return homework


def generate_practice_worksheet(
    content: str,
    question_count: int = 12,
    with_solutions: bool = True
) -> Dict:
    """Generate a practice worksheet with variety of question types.

    Args:
        content: Chapter content
        question_count: Number of questions in worksheet
        with_solutions: Whether to include answer key

    Returns:
        Worksheet with questions and optionally solutions
    """
    max_chars = 4000
    if len(content) > max_chars:
        content = content[:max_chars] + "\n[... content truncated ...]"

    prompt = f"""
Create a practice worksheet with {question_count} questions of mixed types for students to practice.
Mix of: MCQ, fill-in-blanks, short answer, true/false.

Format:
PRACTICE WORKSHEET

Section A: Multiple Choice (3-4 questions)
Q1: Question?
(A) Option A  (B) Option B  (C) Option C  (D) Option D

Section B: Fill in the Blanks (3-4 questions)
Q1: Complete this sentence: _____ is important because...

Section C: True/False (3-4 questions)
Q1: Statement here: T/F

Section D: Short Answer (3-4 questions)
Q1: Explain briefly...

Chapter:
{content}

Worksheet:
"""

    worksheet_text = generate_llm_response(prompt, max_tokens=1500, temperature=0.6)

    worksheet = {
        "title": "Practice Worksheet",
        "content": worksheet_text,
        "total_questions": question_count,
        "with_solutions": with_solutions
    }

    if with_solutions:
        answer_prompt = f"""
Provide complete solutions for this worksheet:

{worksheet_text}

Format as:
ANSWER KEY
Q1: Answer
Q2: Answer
etc.
"""
        answer_key = generate_llm_response(answer_prompt, max_tokens=1200, temperature=0.5)
        worksheet["answer_key"] = answer_key

    return worksheet


def generate_revision_notes(content: str, concise: bool = True) -> str:
    """Generate concise revision notes for quick review.

    Args:
        content: Chapter content
        concise: If True, generate brief notes; else detailed

    Returns:
        Revision notes
    """
    max_chars = 3500
    if len(content) > max_chars:
        content = content[:max_chars] + "\n[... content truncated ...]"

    if concise:
        prompt = f"""
Create CONCISE REVISION NOTES (200-250 words) as bullet points.
Include only the most important points students need to remember.

Format:
KEY POINTS:
• Point 1
• Point 2
...

IMPORTANT FORMULAS/DEFINITIONS:
- Definition 1
- Definition 2
...

Chapter:
{content}

Revision Notes:
"""
    else:
        prompt = f"""
Create DETAILED REVISION NOTES with:
- Summary of each topic
- Key formulas/definitions
- Common mistakes to avoid
- Quick tips for solving problems

Chapter:
{content}

Revision Notes:
"""

    return generate_llm_response(prompt, max_tokens=1200, temperature=0.5)


def generate_glossary(content: str, term_count: int = 20) -> Dict[str, str]:
    """Generate a glossary of important terms from the chapter.

    Args:
        content: Chapter content
        term_count: Number of terms to include

    Returns:
        Dictionary of terms and definitions
    """
    max_chars = 3500
    if len(content) > max_chars:
        content = content[:max_chars] + "\n[... content truncated ...]"

    prompt = f"""
Extract and define the {term_count} most important terms from this chapter.
Create a glossary-style list.

Format:
Term 1: Clear, concise definition
Term 2: Clear, concise definition
...

Chapter:
{content}

Glossary:
"""

    response = generate_llm_response(prompt, max_tokens=1000, temperature=0.5)

    glossary = {}
    for line in response.split('\n'):
        if ':' in line:
            parts = line.split(':', 1)
            if len(parts) == 2:
                term = parts[0].strip().lstrip('0123456789.- ')
                definition = parts[1].strip()
                if term and definition and len(term) < 50:
                    glossary[term] = definition

    return glossary


def generate_question_variations(
    base_question: str,
    content: str,
    count: int = 3
) -> List[str]:
    """Generate variations of a question based on content.

    Useful for creating multiple versions of homework.

    Args:
        base_question: The original question
        content: Chapter content for context
        count: Number of variations

    Returns:
        List of question variations
    """
    max_chars = 2500
    if len(content) > max_chars:
        content = content[:max_chars] + "\n[... content truncated ...]"

    prompt = f"""
Create {count} similar but different versions of this question based on the chapter content.

Original Question: {base_question}

Chapter Context:
{content}

Variations:
"""

    response = generate_llm_response(prompt, max_tokens=600, temperature=0.7)

    variations = []
    for line in response.split('\n'):
        line = line.strip()
        if line and not line.startswith('Variation'):
            # Remove numbering
            line = re.sub(r'^\d+[.:\-\)]\s*', '', line)
            if line:
                variations.append(line)

    return variations[:count]


def parse_homework_questions(text: str) -> List[Dict]:
    """Parse homework questions from formatted text.

    Args:
        text: Formatted homework text

    Returns:
        List of question dictionaries
    """
    questions = []
    current_q = None

    for line in text.split('\n'):
        line = line.strip()
        if line.startswith('Q') and ':' in line:
            if current_q:
                questions.append(current_q)
            current_q = {
                'question': line.split(':', 1)[1].strip(),
                'answer': ''
            }
        elif ('Answer:' in line or 'Answer:' in line) and current_q:
            current_q['answer'] = line.split('Answer:', 1)[1].strip() if 'Answer:' in line else ''

    if current_q:
        questions.append(current_q)

    return [q for q in questions if q.get('question') and q.get('answer')]

