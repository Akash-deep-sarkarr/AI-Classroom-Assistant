"""
AI Classroom Assistant Modules Package
Main module initialization for all teaching material generators
"""

from modules.llama_model import generate_llm_response
from modules.pdf_extractor import extract_text_from_pdf, clean_text, chunk_text, extract_and_process_pdf
from modules.vectorstore import build_vectorstore, retrieve_relevant_chunks
from modules.notes_generator import generate_lecture_notes, generate_learning_outcomes, generate_key_concepts
from modules.quiz_generator import (
    generate_mcq_questions,
    generate_fill_blanks,
    generate_truefalse,
    generate_short_answer,
    generate_long_answer,
    generate_hots_questions,
    combine_question_bank
)
from modules.homework_generator import (
    generate_homework_set,
    generate_practice_worksheet,
    generate_revision_notes,
    generate_glossary
)
from modules.rag_chatbot import (
    chatbot_respond,
    explain_concept,
    generate_examples,
    generate_common_mistakes,
    generate_discussion_questions
)
from modules.export_manager import (
    export_to_txt,
    export_to_docx,
    export_to_pdf,
    create_combined_material
)
from modules.utils import (
    clean_text as util_clean_text,
    extract_sentences,
    extract_paragraphs,
    truncate_text,
    get_text_statistics
)

__all__ = [
    'generate_llm_response',
    'extract_text_from_pdf',
    'clean_text',
    'chunk_text',
    'extract_and_process_pdf',
    'build_vectorstore',
    'retrieve_relevant_chunks',
    'generate_lecture_notes',
    'generate_learning_outcomes',
    'generate_key_concepts',
    'generate_mcq_questions',
    'generate_fill_blanks',
    'generate_truefalse',
    'generate_short_answer',
    'generate_long_answer',
    'generate_hots_questions',
    'combine_question_bank',
    'generate_homework_set',
    'generate_practice_worksheet',
    'generate_revision_notes',
    'generate_glossary',
    'chatbot_respond',
    'explain_concept',
    'generate_examples',
    'generate_common_mistakes',
    'generate_discussion_questions',
    'export_to_txt',
    'export_to_docx',
    'export_to_pdf',
    'create_combined_material',
    'extract_sentences',
    'extract_paragraphs',
    'truncate_text',
    'get_text_statistics',
]

