"""
RAG Chatbot Module
Allows teachers to ask questions about the chapter with context-aware responses
"""

from modules.vectorstore import retrieve_relevant_chunks
from modules.llama_model import generate_llm_response
from typing import List, Dict


def chatbot_respond(question: str, k: int = 4, score_threshold: float = 0.2) -> str:
    """Generate a response to a teacher's question using RAG.

    Retrieves relevant chunks from the document and uses them as context
    for generating an accurate answer.

    Args:
        question: Teacher's question
        k: Number of context chunks to retrieve
        score_threshold: Minimum similarity score for retrieval

    Returns:
        Generated answer
    """
    # Retrieve relevant chunks
    context_chunks = retrieve_relevant_chunks(
        question,
        k=k,
        score_threshold=score_threshold
    )

    if not context_chunks:
        return "❌ I couldn't find relevant information about this in the uploaded document. Please try rephrasing your question."

    # Build context from chunks
    context = "\n".join(context_chunks)

    prompt = f"""
You are an expert educator helping a teacher understand the chapter content.
Use ONLY the provided context to answer the question. Do not add information from outside the context.

CONTEXT FROM DOCUMENT:
{context}

TEACHER'S QUESTION: {question}

ANSWER:
"""

    answer = generate_llm_response(prompt, max_tokens=300, temperature=0.5)
    return answer


def generate_examples(question: str, content: str, count: int = 2) -> List[str]:
    """Generate real-world examples for a concept.

    Args:
        question: The concept or question
        content: Chapter content for context
        count: Number of examples

    Returns:
        List of examples
    """
    max_chars = 2500
    if len(content) > max_chars:
        content = content[:max_chars]

    prompt = f"""
Generate {count} clear, real-world examples for this concept/question based on the chapter context.

Concept: {question}

Chapter Context:
{content}

Examples:
"""

    response = generate_llm_response(prompt, max_tokens=600, temperature=0.7)

    examples = []
    for line in response.split('\n'):
        line = line.strip()
        if line and not line.startswith('Example'):
            line = line.lstrip('0123456789.- ')
            if line:
                examples.append(line)

    return examples[:count]


def explain_concept(concept: str, content: str, level: str = "intermediate") -> str:
    """Explain a concept at a specific level.

    Args:
        concept: Concept to explain
        content: Chapter content
        level: "simple", "intermediate", or "advanced"

    Returns:
        Explanation
    """
    max_chars = 3000
    if len(content) > max_chars:
        content = content[:max_chars]

    level_text = {
        "simple": "very simple, understandable terms suitable for beginners",
        "intermediate": "moderate detail, explaining mechanisms and relationships",
        "advanced": "detailed technical explanation with nuances and exceptions"
    }[level]

    prompt = f"""
Explain this concept in {level_text}.

Concept: {concept}

Chapter Context:
{content}

Explanation:
"""

    return generate_llm_response(prompt, max_tokens=800, temperature=0.6)


def generate_quick_tips(content: str, topic: str = None, count: int = 5) -> List[str]:
    """Generate quick teaching tips for a topic.

    Args:
        content: Chapter content
        topic: Optional specific topic
        count: Number of tips

    Returns:
        List of teaching tips
    """
    max_chars = 2500
    if len(content) > max_chars:
        content = content[:max_chars]

    topic_text = f"for teaching {topic}" if topic else ""

    prompt = f"""
Generate {count} practical teaching tips {topic_text} based on this chapter content.
Tips should be actionable and help teachers explain better.

Chapter:
{content}

Tips:
"""

    response = generate_llm_response(prompt, max_tokens=700, temperature=0.6)

    tips = []
    for line in response.split('\n'):
        line = line.strip()
        if line and not line.startswith('Tip'):
            line = line.lstrip('0123456789.- ')
            if line:
                tips.append(line)

    return tips[:count]


def generate_common_mistakes(content: str, count: int = 5) -> Dict[str, str]:
    """Identify common student mistakes and corrections.

    Args:
        content: Chapter content
        count: Number of common mistakes

    Returns:
        Dictionary of misconceptions and corrections
    """
    max_chars = 3000
    if len(content) > max_chars:
        content = content[:max_chars]

    prompt = f"""
Identify {count} common student misconceptions or mistakes related to this chapter.
For each, provide the correct understanding.

Format:
Mistake 1: Common misconception here
Correction: What students should understand instead

Chapter:
{content}

Common Mistakes:
"""

    response = generate_llm_response(prompt, max_tokens=1000, temperature=0.6)

    mistakes = {}
    current_mistake = None

    for line in response.split('\n'):
        line = line.strip()
        if 'Mistake' in line and ':' in line:
            current_mistake = line.split(':', 1)[1].strip()
        elif 'Correction:' in line and current_mistake:
            correction = line.split(':', 1)[1].strip()
            mistakes[current_mistake] = correction
            current_mistake = None

    return mistakes


def generate_discussion_questions(content: str, count: int = 5) -> List[str]:
    """Generate discussion questions for classroom engagement.

    Args:
        content: Chapter content
        count: Number of questions

    Returns:
        List of discussion questions
    """
    max_chars = 3000
    if len(content) > max_chars:
        content = content[:max_chars]

    prompt = f"""
Generate {count} thoughtful discussion questions to engage students in classroom discussion.
Questions should encourage critical thinking and participation.

Chapter:
{content}

Discussion Questions:
"""

    response = generate_llm_response(prompt, max_tokens=800, temperature=0.7)

    questions = []
    for line in response.split('\n'):
        line = line.strip()
        if line.endswith('?'):
            line = line.lstrip('0123456789.- ')
            if line and len(line) > 10:
                questions.append(line)

    return questions[:count]


def answer_multiple_questions(questions: List[str], content: str) -> Dict[str, str]:
    """Answer multiple questions in one call (more efficient).

    Args:
        questions: List of questions to answer
        content: Chapter content for context

    Returns:
        Dictionary of questions and answers
    """
    answers = {}

    for question in questions:
        answer = chatbot_respond(question)
        answers[question] = answer

    return answers


def get_chapter_summary_for_teacher(content: str) -> str:
    """Get a summary of the chapter specifically for teacher preparation.

    Args:
        content: Chapter content

    Returns:
        Teacher-focused summary
    """
    max_chars = 4000
    if len(content) > max_chars:
        content = content[:max_chars]

    prompt = f"""
Provide a summary of this chapter from a TEACHER'S perspective.
Include:
- Main learning objectives
- Key concepts to focus on
- Potential areas of student confusion
- Real-world connections to make
- Assessment considerations

Chapter:
{content}

Teacher Summary:
"""

    return generate_llm_response(prompt, max_tokens=1200, temperature=0.6)

