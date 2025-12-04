"""
ClassroomGPT – AI Assistant for Teachers (Offline)
An offline AI-powered tool that helps teachers instantly generate high-quality teaching materials
"""

import streamlit as st
import os
from modules import (
    pdf_extractor, vectorstore, notes_generator, quiz_generator,
    homework_generator, rag_chatbot, export_manager, utils
)

# Page configuration
st.set_page_config(
    page_title="ClassroomGPT",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced Custom CSS with Modern Design
st.markdown("""
<style>
    * {
        font-family: 'Segoe UI', 'Helvetica Neue', sans-serif;
    }
    
    .main-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 40px;
        border-radius: 15px;
        margin-bottom: 30px;
        color: white;
        box-shadow: 0 8px 32px rgba(102, 126, 234, 0.3);
    }
    
    .main-title {
        font-size: 3.5em;
        font-weight: 800;
        color: #ffffff;
        margin: 0;
        text-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
        letter-spacing: -1px;
    }
    
    .subtitle {
        font-size: 1.2em;
        color: #e0e0ff;
        margin-top: 10px;
        font-weight: 300;
    }
    
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(5, 1fr);
        gap: 15px;
        margin-top: 20px;
    }
    
    .feature-box {
        background: rgba(255, 255, 255, 0.15);
        border: 1px solid rgba(255, 255, 255, 0.25);
        border-radius: 10px;
        padding: 15px;
        text-align: center;
        color: white;
        font-size: 0.9em;
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    
    .feature-box:hover {
        background: rgba(255, 255, 255, 0.25);
        transform: translateY(-5px);
    }
    
    .section-header {
        color: #667eea;
        font-size: 2em;
        font-weight: 700;
        margin-top: 30px;
        margin-bottom: 20px;
        padding-bottom: 15px;
        border-bottom: 3px solid #667eea;
    }
    
    .tab-label {
        font-weight: 600;
        font-size: 1.1em;
    }
    
    .success-box {
        background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
        border: none;
        border-radius: 10px;
        padding: 20px;
        margin: 15px 0;
        box-shadow: 0 4px 15px rgba(132, 250, 176, 0.2);
        color: #2d5016;
    }
    
    .info-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border: none;
        border-radius: 10px;
        padding: 20px;
        margin: 15px 0;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.2);
        color: white;
    }
    
    .warning-box {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        border: none;
        border-radius: 10px;
        padding: 20px;
        margin: 15px 0;
        box-shadow: 0 4px 15px rgba(245, 87, 108, 0.2);
        color: white;
    }
    
    .button-custom {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 12px 30px;
        border-radius: 8px;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .button-custom:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    
    .card {
        background: white;
        border-radius: 12px;
        padding: 20px;
        margin: 15px 0;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
        border: 1px solid rgba(102, 126, 234, 0.1);
        transition: all 0.3s ease;
    }
    
    .card:hover {
        box-shadow: 0 8px 30px rgba(102, 126, 234, 0.15);
        border-color: #667eea;
    }
    
    .sidebar-title {
        color: #667eea;
        font-size: 1.5em;
        font-weight: 700;
    }
    
    .progress-bar {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        height: 4px;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 12px;
        padding: 20px;
        color: white;
        text-align: center;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.2);
    }
    
    .metric-value {
        font-size: 2em;
        font-weight: 700;
        margin: 10px 0;
    }
    
    .metric-label {
        font-size: 0.9em;
        opacity: 0.9;
    }
</style>
""", unsafe_allow_html=True)

# Document path
DOC_PATH = "data/latest_document.txt"

# Initialize session state
if "document_loaded" not in st.session_state:
    st.session_state.document_loaded = False
    st.session_state.document_content = ""
    st.session_state.document_name = ""
    st.session_state.chunks = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Header with gradient background
st.markdown("""
<div class="main-container">
    <h1 class="main-title">🎓 ClassroomGPT</h1>
    <p class="subtitle">AI Assistant for Teachers (Offline)</p>
    <p style="margin-top: 15px; font-size: 1.05em;">
        🚀 Generate professional teaching materials in seconds • 🔒 100% Offline • ⚡ Lightning-fast • 🎯 AI-Powered
    </p>
</div>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.markdown("""
<div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
            border-radius: 12px; 
            padding: 20px; 
            color: white; 
            margin-bottom: 20px;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.2);">
    <h2 style="margin: 0 0 10px 0;">📚 ClassroomGPT</h2>
    <p style="margin: 0; font-size: 0.9em; opacity: 0.9;">Upload your teaching materials and generate content instantly!</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

# Sidebar: Document Upload
st.sidebar.markdown("### 📤 Upload Your Document")
uploaded_file = st.sidebar.file_uploader(
    "Choose a PDF or TXT file",
    type=["pdf", "txt"],
    help="📋 Upload textbook chapters, lecture notes, or any educational content"
)

if uploaded_file:
    try:
        # Extract text based on file type
        if uploaded_file.name.endswith(".pdf"):
            text_content = pdf_extractor.extract_text_from_pdf(uploaded_file)
        else:
            text_content = uploaded_file.read().decode("utf-8")

        # Clean and save
        cleaned_text = pdf_extractor.clean_text(text_content)

        # Create data directory if not exists
        os.makedirs("data", exist_ok=True)

        with open(DOC_PATH, "w", encoding="utf-8") as f:
            f.write(cleaned_text)

        # Chunk text for embedding
        chunks = pdf_extractor.chunk_text(cleaned_text, chunk_size=1000)

        # Build vectorstore
        vectorstore.build_vectorstore(chunks)

        # Update session state
        st.session_state.document_loaded = True
        st.session_state.document_content = cleaned_text
        st.session_state.document_name = uploaded_file.name
        st.session_state.chunks = chunks

        st.sidebar.success("✅ Document uploaded and processed!")
        st.sidebar.info(f"📄 {uploaded_file.name}\n\n"
                       f"📊 Stats:\n"
                       f"- Words: {len(cleaned_text.split())}\n"
                       f"- Characters: {len(cleaned_text)}\n"
                       f"- Chunks: {len(chunks)}")

    except Exception as e:
        st.sidebar.error(f"❌ Error processing file: {e}")

# Main content
if st.session_state.document_loaded:
    st.markdown("<div class='main-title'>🧠 AI Classroom Assistant</div>", unsafe_allow_html=True)
    st.markdown(f"**Current Document:** {st.session_state.document_name}")
    st.markdown("---")

    # Create tabs
    tabs = st.tabs([
        "📝 Lecture Notes",
        "⚡ Quiz Generator",
        "🎒 Homework",
        "💬 Chatbot",
        "📊 Analytics",
        "📤 Export"
    ])

    # TAB 1: Lecture Notes
    with tabs[0]:
        st.markdown("<div class='section-header'>📝 Generate Lecture Notes</div>", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            notes_mode = st.radio(
                "Select Notes Type",
                ["Short", "Medium", "Detailed"],
                help="Choose the level of detail for lecture notes"
            )
        with col2:
            notes_style = st.selectbox(
                "Include Additional",
                ["Basic Notes", "With Learning Outcomes", "With Key Concepts", "Complete Package"]
            )

        if st.button("🚀 Generate Lecture Notes", key="btn_notes"):
            with st.spinner("Generating comprehensive lecture notes..."):
                notes = notes_generator.generate_lecture_notes(
                    st.session_state.document_content,
                    document_length=notes_mode.lower()
                )
                st.markdown("### 📄 Lecture Notes")
                st.text_area("", value=notes, height=400, disabled=True)

                # Additional content
                if "Learning" in notes_style or "Complete" in notes_style:
                    outcomes = notes_generator.generate_learning_outcomes(
                        st.session_state.document_content,
                        count=5
                    )
                    st.markdown("### 🎯 Learning Outcomes")
                    for i, outcome in enumerate(outcomes, 1):
                        st.write(f"{i}. {outcome}")

                if "Concepts" in notes_style or "Complete" in notes_style:
                    concepts = notes_generator.generate_key_concepts(
                        st.session_state.document_content,
                        count=5
                    )
                    st.markdown("### 🔑 Key Concepts")
                    for concept, explanation in concepts.items():
                        st.markdown(f"**{concept}:** {explanation}")

        # Summary generation
        st.markdown("---")
        st.subheader("📑 Chapter Summary")

        col1, col2 = st.columns(2)
        with col1:
            summary_style = st.radio(
                "Summary Style",
                ["Concise", "Detailed", "Bullet Points"]
            )

        if st.button("📋 Generate Summary", key="btn_summary"):
            with st.spinner("Creating summary..."):
                summary = notes_generator.generate_summary(
                    st.session_state.document_content,
                    style=summary_style.lower()
                )
                st.text_area("Summary", value=summary, height=300, disabled=True)

    # TAB 2: Quiz Generator
    with tabs[1]:
        st.markdown("<div class='section-header'>⚡ Quiz & Question Generator</div>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)

        with col1:
            question_type = st.multiselect(
                "Question Types",
                ["MCQ", "Fill-Blank", "True/False", "Short Answer", "Long Answer", "HOTS"],
                default=["MCQ", "True/False"],
                help="Select which question types to generate"
            )

        with col2:
            difficulty = st.selectbox(
                "Difficulty Level",
                ["Easy", "Medium", "Hard"],
                help="Adjust question difficulty"
            )

        with col3:
            total_q = st.number_input(
                "Number of Questions",
                min_value=5,
                max_value=30,
                value=10,
                help="Total questions to generate"
            )

        if st.button("🎯 Generate Quiz", key="btn_quiz"):
            with st.spinner("Generating questions..."):
                quiz_bank = {}

                if "MCQ" in question_type:
                    quiz_bank["MCQ"] = quiz_generator.generate_mcq_questions(
                        st.session_state.document_content,
                        count=min(10, total_q),
                        difficulty=difficulty.lower()
                    )

                if "Fill-Blank" in question_type:
                    quiz_bank["Fill-in-the-Blank"] = quiz_generator.generate_fill_blanks(
                        st.session_state.document_content,
                        count=min(8, total_q),
                        difficulty=difficulty.lower()
                    )

                if "True/False" in question_type:
                    quiz_bank["True/False"] = quiz_generator.generate_truefalse(
                        st.session_state.document_content,
                        count=min(8, total_q),
                        difficulty=difficulty.lower()
                    )

                if "Short Answer" in question_type:
                    quiz_bank["Short Answer"] = quiz_generator.generate_short_answer(
                        st.session_state.document_content,
                        count=min(6, total_q),
                        difficulty=difficulty.lower()
                    )

                if "Long Answer" in question_type:
                    quiz_bank["Long Answer"] = quiz_generator.generate_long_answer(
                        st.session_state.document_content,
                        count=min(4, total_q)
                    )

                if "HOTS" in question_type:
                    quiz_bank["HOTS"] = quiz_generator.generate_hots_questions(
                        st.session_state.document_content,
                        count=min(5, total_q)
                    )

                # Display questions
                for q_type, questions in quiz_bank.items():
                    st.markdown(f"### {q_type}")
                    for i, q in enumerate(questions, 1):
                        st.markdown(f"**Q{i}: {q.get('question', 'Question')}**")
                        if 'options' in q:
                            for j, opt in enumerate(q['options']):
                                st.write(f"   {chr(65+j)}. {opt}")
                        if 'answer' in q:
                            st.info(f"✅ Answer: {q['answer']}")
                        st.markdown("---")

    # TAB 3: Homework
    with tabs[2]:
        st.markdown("<div class='section-header'>🎒 Homework & Worksheets</div>", unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            hw_type = st.radio(
                "Generate",
                ["Homework Set", "Practice Worksheet", "Revision Notes", "Glossary"]
            )

        with col2:
            if hw_type == "Homework Set":
                hw_count = st.number_input("Questions", min_value=10, max_value=30, value=15)
            elif hw_type == "Practice Worksheet":
                hw_count = st.number_input("Questions", min_value=8, max_value=20, value=12)
            else:
                hw_count = st.number_input("Items", min_value=5, max_value=30, value=20)

        if st.button("📚 Generate", key="btn_homework"):
            with st.spinner("Creating homework materials..."):
                if hw_type == "Homework Set":
                    homework = homework_generator.generate_homework_set(
                        st.session_state.document_content,
                        total_questions=hw_count
                    )
                    for difficulty, questions in homework.items():
                        if difficulty != "total":
                            st.markdown(f"### {difficulty.upper()} Level")
                            for i, q in enumerate(questions, 1):
                                st.markdown(f"**Q{i}: {q.get('question', '')}**")
                                st.write(f"Answer: {q.get('answer', '')}")
                                st.markdown("---")

                elif hw_type == "Practice Worksheet":
                    worksheet = homework_generator.generate_practice_worksheet(
                        st.session_state.document_content,
                        question_count=hw_count
                    )
                    st.markdown(worksheet['content'])
                    if worksheet.get('answer_key'):
                        st.markdown("### Answer Key")
                        st.markdown(worksheet['answer_key'])

                elif hw_type == "Revision Notes":
                    revision = homework_generator.generate_revision_notes(
                        st.session_state.document_content,
                        concise=True
                    )
                    st.markdown(revision)

                elif hw_type == "Glossary":
                    glossary = homework_generator.generate_glossary(
                        st.session_state.document_content,
                        term_count=hw_count
                    )
                    st.markdown("### Glossary")
                    for term, definition in glossary.items():
                        st.markdown(f"**{term}:** {definition}")

    # TAB 4: Chatbot
    with tabs[3]:
        st.markdown("<div class='section-header'>💬 Ask Questions About the Chapter</div>", unsafe_allow_html=True)

        user_question = st.text_input(
            "Ask anything about the uploaded document...",
            placeholder="E.g., Explain photosynthesis, What is..., How does..."
        )

        if user_question:
            with st.spinner("Thinking..."):
                answer = rag_chatbot.chatbot_respond(user_question, k=4)
                st.markdown("### 🤖 Response")
                st.info(answer)

        # Display chat history
        if st.session_state.chat_history:
            st.markdown("### 💬 Chat History")
            for msg in st.session_state.chat_history:
                if msg["role"] == "user":
                    st.markdown(f"**👨‍🏫 You:** {msg['content']}")
                else:
                    st.markdown(f"**🤖 Assistant:** {msg['content']}")

        # Additional features
        st.markdown("---")
        col1, col2 = st.columns(2)

        with col1:
            if st.button("💡 Get Common Mistakes"):
                with st.spinner("Analyzing..."):
                    mistakes = rag_chatbot.generate_common_mistakes(
                        st.session_state.document_content,
                        count=5
                    )
                    st.markdown("### ⚠️ Common Student Mistakes")
                    for mistake, correction in mistakes.items():
                        st.markdown(f"**Mistake:** {mistake}")
                        st.markdown(f"**Correction:** {correction}")
                        st.markdown("---")

        with col2:
            if st.button("🎤 Discussion Questions"):
                with st.spinner("Generating..."):
                    questions = rag_chatbot.generate_discussion_questions(
                        st.session_state.document_content,
                        count=5
                    )
                    st.markdown("### 🎤 Discussion Questions")
                    for i, q in enumerate(questions, 1):
                        st.write(f"{i}. {q}")

    # TAB 5: Analytics
    with tabs[4]:
        st.markdown("<div class='section-header'>📊 Document Analytics</div>", unsafe_allow_html=True)

        stats = utils.get_text_statistics(st.session_state.document_content)

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Words", f"{stats['total_words']:,}")
        with col2:
            st.metric("Characters", f"{stats['total_characters']:,}")
        with col3:
            st.metric("Sentences", stats['total_sentences'])
        with col4:
            st.metric("Paragraphs", stats['total_paragraphs'])

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Avg Word Length", f"{stats['avg_word_length']:.2f}")
        with col2:
            st.metric("Avg Sentence Length", f"{stats['avg_sentence_length']:.1f} words")

    # TAB 6: Export
    with tabs[5]:
        st.markdown("<div class='section-header'>📤 Export Materials</div>", unsafe_allow_html=True)

        export_type = st.selectbox(
            "Select Export Format",
            ["PDF", "DOCX", "TXT"],
            help="Choose the file format for download"
        )

        col1, col2 = st.columns(2)
        with col1:
            materials = st.multiselect(
                "What to Include",
                ["Lecture Notes", "Summary", "Quiz", "Homework", "Glossary"],
                default=["Lecture Notes", "Quiz"]
            )

        with col2:
            st.write("Selected materials will be combined into a single document.")

        if st.button("📥 Generate & Download", key="btn_export"):
            with st.spinner("Preparing export..."):
                export_content = {}

                if "Lecture Notes" in materials:
                    notes = notes_generator.generate_lecture_notes(
                        st.session_state.document_content
                    )
                    export_content["Lecture Notes"] = notes

                if "Summary" in materials:
                    summary = notes_generator.generate_summary(
                        st.session_state.document_content
                    )
                    export_content["Summary"] = summary

                if "Quiz" in materials:
                    quiz = quiz_generator.generate_mcq_questions(
                        st.session_state.document_content,
                        count=10
                    )
                    export_content["Quiz"] = quiz

                if "Homework" in materials:
                    homework = homework_generator.generate_homework_set(
                        st.session_state.document_content,
                        total_questions=15
                    )
                    export_content["Homework"] = homework

                if "Glossary" in materials:
                    glossary = homework_generator.generate_glossary(
                        st.session_state.document_content,
                        term_count=20
                    )
                    export_content["Glossary"] = glossary

                # Export to selected format
                if export_type == "PDF":
                    filepath = export_manager.export_to_pdf(export_content)
                elif export_type == "DOCX":
                    filepath = export_manager.export_to_docx(export_content)
                else:
                    filepath = export_manager.export_to_txt(export_content)

                st.success(f"✅ File saved: {filepath}")
                st.markdown(f"📁 Check the `output/` folder for your file!")

else:
    # Welcome screen
    st.markdown("""
    # 🧠 AI Classroom Assistant

    ## Welcome, Teacher! 👨‍🏫

    This is your personal AI-powered teaching assistant that helps you create quality teaching materials in seconds.

    ### 🎯 What Can I Do?

    ✅ **Generate Lecture Notes** - Convert chapters into structured lecture notes  
    ✅ **Create Quizzes** - MCQs, fill-blanks, true/false, and more  
    ✅ **Make Homework** - Customized homework sets with answers  
    ✅ **Answer Questions** - Offline RAG chatbot for any chapter-related questions  
    ✅ **Export Materials** - Download as PDF, DOCX, or TXT  

    ### 🚀 Getting Started

    1. **Upload** a PDF or TXT file containing your chapter/textbook content
    2. **Select** the teaching material you want to generate
    3. **Customize** options (difficulty, number of questions, etc.)
    4. **Generate** materials instantly
    5. **Export** as PDF, DOCX, or TXT

    ### 🔒 Privacy & Offline

    All processing happens **locally** on your computer. No data is sent to external servers.  
    Works completely **offline** - internet not required!

    ---

    **👈 Use the sidebar to upload a document and get started!**
    """)

    st.markdown("---")
    st.info("💡 **Tip:** Start by uploading a textbook chapter (PDF or TXT file)")

