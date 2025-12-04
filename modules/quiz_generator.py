"""
Quiz and Question Generator Module
Generates MCQs, fill-in-the-blanks, true/false, and long answer questions
"""

import re
from typing import List, Dict
from modules.llama_model import generate_llm_response


def generate_mcq_questions(content: str, count: int = 10, difficulty: str = "medium") -> List[Dict]:
    """Generate multiple choice questions.

    Args:
        content: Chapter content
        count: Number of questions
        difficulty: "easy", "medium", or "hard"

    Returns:
        List of MCQ dictionaries
    """
    max_chars = 3500
    if len(content) > max_chars:
        content = content[:max_chars] + "\n[... content truncated ...]"

    difficulty_text = {
        "easy": "simple foundational questions",
        "medium": "questions requiring understanding of key concepts",
        "hard": "challenging questions requiring critical thinking and application"
    }[difficulty]

    prompt = f"""
You are an expert educator. Generate {count} multiple choice questions that are {difficulty_text}.

IMPORTANT: Follow this format EXACTLY:

Q1: What is...?
A. Option A
B. Option B
C. Option C
D. Option D
Answer: B

Q2: How does...?
A. Option A
B. Option B
C. Option C
D. Option D
Answer: A

(Continue for all {count} questions)

Chapter Content:
{content}

Generate questions:
"""

    raw_output = generate_llm_response(prompt, max_tokens=2000, temperature=0.7)

    # Parse MCQ format
    questions = parse_mcq_format(raw_output)

    return questions


def parse_mcq_format(text: str) -> List[Dict]:
    """Parse MCQ format into structured data.

    Args:
        text: Raw LLM output

    Returns:
        List of parsed questions
    """
    pattern = r"Q\d+:\s*(.*?)\s+A\.\s*(.*?)\s+B\.\s*(.*?)\s+C\.\s*(.*?)\s+D\.\s*(.*?)\s+Answer:\s*([ABCD])"
    matches = re.findall(pattern, text, re.DOTALL | re.IGNORECASE)

    questions = []
    for match in matches:
        question, opt_a, opt_b, opt_c, opt_d, answer = match
        questions.append({
            "type": "MCQ",
            "question": question.strip(),
            "options": [opt_a.strip(), opt_b.strip(), opt_c.strip(), opt_d.strip()],
            "answer": answer.strip().upper(),
            "answer_text": [opt_a.strip(), opt_b.strip(), opt_c.strip(), opt_d.strip()]["ABCD".index(answer.strip().upper())]
        })

    return questions


def generate_fill_blanks(content: str, count: int = 8, difficulty: str = "medium") -> List[Dict]:
    """Generate fill-in-the-blank questions.

    Args:
        content: Chapter content
        count: Number of questions
        difficulty: "easy", "medium", or "hard"

    Returns:
        List of fill-blank questions
    """
    max_chars = 3000
    if len(content) > max_chars:
        content = content[:max_chars] + "\n[... content truncated ...]"

    prompt = f"""
Generate {count} fill-in-the-blank questions from this chapter ({difficulty} difficulty).
Format: Question number, question with _____ (blank), and the answer.

Format each as:
1. Complete sentence with _____ blank: ANSWER

Chapter:
{content}

Questions:
"""

    response = generate_llm_response(prompt, max_tokens=1000, temperature=0.6)

    questions = []
    for line in response.split('\n'):
        if ':' in line:
            parts = line.split(':', 1)
            if len(parts) == 2:
                question = parts[0].strip()
                answer = parts[1].strip()
                if '_____' in question or '______' in question:
                    questions.append({
                        "type": "Fill-Blank",
                        "question": question,
                        "answer": answer
                    })

    return questions[:count]


def generate_truefalse(content: str, count: int = 8, difficulty: str = "medium") -> List[Dict]:
    """Generate true/false questions.

    Args:
        content: Chapter content
        count: Number of questions
        difficulty: "easy", "medium", or "hard"

    Returns:
        List of true/false questions
    """
    max_chars = 3000
    if len(content) > max_chars:
        content = content[:max_chars] + "\n[... content truncated ...]"

    prompt = f"""
Generate {count} true/false statements from this chapter ({difficulty} difficulty).
Format: Question number, statement, and T (True) or F (False).

Format each as:
1. Statement about the topic: T/F
Answer: T

Chapter:
{content}

Questions:
"""

    response = generate_llm_response(prompt, max_tokens=1000, temperature=0.6)

    questions = []
    for line in response.split('\n'):
        if line.strip() and ('Answer:' in line or ':' in line):
            if 'Answer:' in line:
                parts = line.split('Answer:')
                if len(parts) == 2:
                    answer = parts[1].strip()[0].upper()
                    if answer in ['T', 'F']:
                        questions.append({
                            "type": "True/False",
                            "question": line.split('Answer:')[0].strip(),
                            "answer": answer
                        })

    return questions[:count]


def generate_short_answer(content: str, count: int = 6, difficulty: str = "medium") -> List[Dict]:
    """Generate short answer questions.

    Args:
        content: Chapter content
        count: Number of questions
        difficulty: "easy", "medium", or "hard"

    Returns:
        List of short answer questions
    """
    max_chars = 3500
    if len(content) > max_chars:
        content = content[:max_chars] + "\n[... content truncated ...]"

    prompt = f"""
Generate {count} short answer questions from this chapter ({difficulty} difficulty).
Each should be answerable in 1-2 sentences.

Format each as:
Q1: Question here?
Answer: Expected answer (1-2 sentences)

Chapter:
{content}

Questions:
"""

    response = generate_llm_response(prompt, max_tokens=1200, temperature=0.6)

    questions = []
    current_q = None
    for line in response.split('\n'):
        line = line.strip()
        if line.startswith('Q'):
            if ':' in line:
                current_q = {'type': 'Short Answer', 'question': line.split(':', 1)[1].strip()}
        elif 'Answer:' in line and current_q:
            current_q['answer'] = line.split('Answer:', 1)[1].strip()
            questions.append(current_q)
            current_q = None

    return questions[:count]


def generate_long_answer(content: str, count: int = 4) -> List[Dict]:
    """Generate long answer/essay questions.

    Args:
        content: Chapter content
        count: Number of questions

    Returns:
        List of essay questions
    """
    max_chars = 4000
    if len(content) > max_chars:
        content = content[:max_chars] + "\n[... content truncated ...]"

    prompt = f"""
Generate {count} long answer/essay questions suitable for comprehensive answers (200-300 words).
These should require analysis, synthesis, or application of concepts.

Format:
Q1: Essay question here?
Expected Answer: Brief outline of key points to cover

Chapter:
{content}

Questions:
"""

    response = generate_llm_response(prompt, max_tokens=1500, temperature=0.6)

    questions = []
    current_q = None
    for line in response.split('\n'):
        line = line.strip()
        if line.startswith('Q'):
            if ':' in line:
                current_q = {'type': 'Long Answer', 'question': line.split(':', 1)[1].strip()}
        elif 'Expected Answer:' in line and current_q:
            current_q['answer'] = line.split('Expected Answer:', 1)[1].strip()
            questions.append(current_q)
            current_q = None

    return questions[:count]


def generate_hots_questions(content: str, count: int = 5) -> List[Dict]:
    """Generate HOTS (Higher Order Thinking Skills) questions.

    These require analysis, evaluation, and creation levels of thinking.

    Args:
        content: Chapter content
        count: Number of HOTS questions

    Returns:
        List of HOTS questions with model answers
    """
    max_chars = 4000
    if len(content) > max_chars:
        content = content[:max_chars] + "\n[... content truncated ...]"

    prompt = f"""
Generate {count} HOTS (Higher Order Thinking Skills) questions that require:
- Analysis: Breaking down concepts
- Evaluation: Judging and critiquing
- Creation: Building new ideas

Make questions thoughtful and encourage critical thinking.

Format:
Q1: Analytical/Evaluative/Creative question?
Model Answer: Suggested answer (3-5 key points)

Chapter:
{content}

HOTS Questions:
"""

    response = generate_llm_response(prompt, max_tokens=1500, temperature=0.7)

    questions = []
    current_q = None
    for line in response.split('\n'):
        line = line.strip()
        if line.startswith('Q'):
            if ':' in line:
                current_q = {'type': 'HOTS', 'question': line.split(':', 1)[1].strip()}
        elif 'Model Answer:' in line and current_q:
            current_q['answer'] = line.split('Model Answer:', 1)[1].strip()
            questions.append(current_q)
            current_q = None

    return questions[:count]


def combine_question_bank(
    content: str,
    include_mcq: bool = True,
    include_fill: bool = True,
    include_tf: bool = True,
    include_short: bool = True,
    include_long: bool = False,
    include_hots: bool = False
) -> Dict[str, List]:
    """Generate a comprehensive question bank with multiple question types.

    Args:
        content: Chapter content
        include_*: Whether to include each question type

    Returns:
        Dictionary containing all question types
    """
    question_bank = {}

    if include_mcq:
        question_bank["MCQ"] = generate_mcq_questions(content, count=10)

    if include_fill:
        question_bank["Fill-in-the-Blank"] = generate_fill_blanks(content, count=8)

    if include_tf:
        question_bank["True/False"] = generate_truefalse(content, count=8)

    if include_short:
        question_bank["Short Answer"] = generate_short_answer(content, count=6)

    if include_long:
        question_bank["Long Answer"] = generate_long_answer(content, count=4)

    if include_hots:
        question_bank["HOTS"] = generate_hots_questions(content, count=5)

    return question_bank

