"""
Export Manager Module
Handles exporting teaching materials as PDF, DOCX, and TXT
"""

import os
from datetime import datetime
from typing import Dict, List

# Lazy imports for optional dependencies
try:
    from docx import Document
    from docx.shared import Pt, RGBColor, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    HAS_DOCX = True
except ImportError:
    HAS_DOCX = False
    Document = None

try:
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
    from reportlab.lib import colors
    HAS_REPORTLAB = True
except ImportError:
    HAS_REPORTLAB = False


def ensure_output_dir(subdir: str = "") -> str:
    """Ensure output directory exists.

    Args:
        subdir: Subdirectory name (optional)

    Returns:
        Path to the output directory
    """
    if subdir:
        path = os.path.join("output", subdir)
    else:
        path = "output"

    os.makedirs(path, exist_ok=True)
    return path


def export_to_txt(
    content: Dict,
    filename: str = None,
    include_title: bool = True
) -> str:
    """Export content to text file.

    Args:
        content: Dictionary with content to export
        filename: Output filename (without extension)
        include_title: Whether to include title and metadata

    Returns:
        Path to saved file
    """
    if not filename:
        filename = f"teaching_material_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

    output_dir = ensure_output_dir()
    filepath = os.path.join(output_dir, f"{filename}.txt")

    with open(filepath, 'w', encoding='utf-8') as f:
        if include_title:
            f.write("=" * 60 + "\n")
            f.write("TEACHING MATERIAL\n")
            f.write("=" * 60 + "\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 60 + "\n\n")

        # Write content based on type
        if isinstance(content, dict):
            for key, value in content.items():
                f.write(f"\n{'=' * 40}\n")
                f.write(f"{key.upper()}\n")
                f.write(f"{'=' * 40}\n")
                if isinstance(value, list):
                    for i, item in enumerate(value, 1):
                        if isinstance(item, dict):
                            f.write(f"\n{i}. {item.get('question', 'Question')}\n")
                            if 'options' in item:
                                for j, opt in enumerate(item['options']):
                                    f.write(f"   {chr(65+j)}. {opt}\n")
                            if 'answer' in item:
                                f.write(f"   Answer: {item['answer']}\n")
                        else:
                            f.write(f"{i}. {item}\n")
                elif isinstance(value, str):
                    f.write(f"{value}\n")

        else:
            f.write(str(content))

    return filepath


def export_to_docx(
    content: Dict,
    filename: str = None,
    include_cover: bool = True
) -> str:
    """Export content to DOCX file.

    Args:
        content: Dictionary with content to export
        filename: Output filename (without extension)
        include_cover: Whether to include a cover page

    Returns:
        Path to saved file
    """
    if not HAS_DOCX:
        # Fallback to TXT if docx not available
        return export_to_txt(content, filename)

    if not filename:
        filename = f"teaching_material_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

    output_dir = ensure_output_dir()
    filepath = os.path.join(output_dir, f"{filename}.docx")

    doc = Document()

    # Set default font
    style = doc.styles['Normal']
    style.font.name = 'Calibri'
    style.font.size = Pt(11)

    # Cover page
    if include_cover:
        title = doc.add_heading('Teaching Material', 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER

        subtitle = doc.add_paragraph('Generated Content')
        subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

        date_para = doc.add_paragraph(f"Date: {datetime.now().strftime('%Y-%m-%d')}")
        date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

        doc.add_page_break()

    # Add content
    if isinstance(content, dict):
        for section_key, section_value in content.items():
            # Section heading
            heading = doc.add_heading(section_key.replace('_', ' ').title(), level=1)

            if isinstance(section_value, list):
                for i, item in enumerate(section_value, 1):
                    if isinstance(item, dict):
                        question_text = item.get('question', f'Question {i}')
                        doc.add_heading(f"Q{i}: {question_text}", level=2)

                        if 'options' in item:
                            for j, opt in enumerate(item['options']):
                                doc.add_paragraph(
                                    f"{chr(65+j)}. {opt}",
                                    style='List Bullet'
                                )

                        if 'answer' in item:
                            answer_para = doc.add_paragraph(
                                f"Answer: {item['answer']}",
                                style='Normal'
                            )
                            answer_para.runs[0].bold = True

                        doc.add_paragraph()  # Spacing

                    else:
                        doc.add_paragraph(f"{i}. {item}")

            elif isinstance(section_value, str):
                # Split long text into paragraphs
                for para_text in section_value.split('\n\n'):
                    if para_text.strip():
                        doc.add_paragraph(para_text.strip())

    doc.save(filepath)
    return filepath


def export_to_pdf(
    content: Dict,
    filename: str = None,
    include_cover: bool = True
) -> str:
    """Export content to PDF file.

    Args:
        content: Dictionary with content to export
        filename: Output filename (without extension)
        include_cover: Whether to include a cover page

    Returns:
        Path to saved file
    """
    if not HAS_REPORTLAB:
        # Fallback to TXT if reportlab not available
        return export_to_txt(content, filename)

    if not filename:
        filename = f"teaching_material_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

    output_dir = ensure_output_dir()
    filepath = os.path.join(output_dir, f"{filename}.pdf")

    # Create PDF document
    doc = SimpleDocTemplate(filepath, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1a5490'),
        spaceAfter=30,
        alignment=1  # Center
    )

    section_style = ParagraphStyle(
        'CustomSection',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#2472ac'),
        spaceAfter=12,
        spaceBefore=12
    )

    # Cover page
    if include_cover:
        story.append(Spacer(1, 2 * inch))
        story.append(Paragraph("Teaching Material", title_style))
        story.append(Spacer(1, 0.5 * inch))
        story.append(Paragraph("Generated Content", styles['Normal']))
        story.append(Paragraph(f"Date: {datetime.now().strftime('%Y-%m-%d')}", styles['Normal']))
        story.append(PageBreak())

    # Add content sections
    if isinstance(content, dict):
        for section_key, section_value in content.items():
            story.append(Paragraph(section_key.replace('_', ' ').title(), section_style))

            if isinstance(section_value, list):
                for i, item in enumerate(section_value, 1):
                    if isinstance(item, dict):
                        # Question
                        q_text = item.get('question', f'Question {i}')
                        story.append(Paragraph(f"<b>Q{i}: {q_text}</b>", styles['Normal']))

                        # Options
                        if 'options' in item:
                            for j, opt in enumerate(item['options']):
                                story.append(
                                    Paragraph(f"{chr(65+j)}. {opt}", styles['Normal'])
                                )

                        # Answer
                        if 'answer' in item:
                            story.append(
                                Paragraph(f"<b>Answer:</b> {item['answer']}", styles['Normal'])
                            )

                        story.append(Spacer(1, 0.2 * inch))

                    else:
                        story.append(Paragraph(f"{i}. {item}", styles['Normal']))

            elif isinstance(section_value, str):
                for para in section_value.split('\n\n'):
                    if para.strip():
                        story.append(Paragraph(para.strip(), styles['Normal']))
                        story.append(Spacer(1, 0.1 * inch))

            story.append(PageBreak())

    # Build PDF
    doc.build(story)
    return filepath


def create_quiz_answer_key(
    quiz_data: Dict[str, List],
    filename: str = None,
    format: str = "txt"
) -> str:
    """Create an answer key for quizzes.

    Args:
        quiz_data: Quiz data with answers
        filename: Output filename
        format: "txt", "docx", or "pdf"

    Returns:
        Path to saved file
    """
    if not filename:
        filename = f"answer_key_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

    answer_key = {
        "Answer Key": []
    }

    for section_name, questions in quiz_data.items():
        answer_key[f"Answer Key - {section_name}"] = []
        for i, q in enumerate(questions, 1):
            answer_key[f"Answer Key - {section_name}"].append(
                f"Q{i}: {q.get('answer', 'N/A')}"
            )

    if format.lower() == "txt":
        return export_to_txt(answer_key, filename)
    elif format.lower() == "docx":
        return export_to_docx(answer_key, filename)
    elif format.lower() == "pdf":
        return export_to_pdf(answer_key, filename)


def create_combined_material(
    notes: str = None,
    summary: str = None,
    quiz_data: Dict = None,
    homework_data: Dict = None,
    filename: str = None,
    format: str = "pdf"
) -> str:
    """Create a combined document with all teaching materials.

    Args:
        notes: Lecture notes
        summary: Chapter summary
        quiz_data: Quiz questions
        homework_data: Homework questions
        filename: Output filename
        format: "txt", "docx", or "pdf"

    Returns:
        Path to saved file
    """
    if not filename:
        filename = f"complete_material_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

    combined = {}

    if notes:
        combined["Lecture Notes"] = notes

    if summary:
        combined["Chapter Summary"] = summary

    if quiz_data:
        combined["Quiz Questions"] = quiz_data

    if homework_data:
        combined["Homework"] = homework_data

    if format.lower() == "txt":
        return export_to_txt(combined, filename)
    elif format.lower() == "docx":
        return export_to_docx(combined, filename)
    elif format.lower() == "pdf":
        return export_to_pdf(combined, filename)


def list_exported_files() -> List[str]:
    """List all exported files.

    Returns:
        List of exported file paths
    """
    output_dir = ensure_output_dir()
    files = []

    for file in os.listdir(output_dir):
        filepath = os.path.join(output_dir, file)
        if os.path.isfile(filepath):
            files.append(filepath)

    return files

