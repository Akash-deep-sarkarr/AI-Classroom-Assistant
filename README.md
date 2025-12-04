# 🧠 AI Classroom Assistant for Teachers (Offline)

A local AI tool that helps teachers instantly generate lecture notes, quizzes, homework, summaries, and teaching materials — **completely offline**.

## 🎯 Why This Tool?

Teachers spend countless hours preparing lesson plans, creating question papers, summarizing chapters, and making teaching materials. This repetitive workload reduces time for actual teaching.

**Our Solution:** An offline, AI-powered classroom assistant using local Mistral 7B GGUF model + RAG to automate teaching material creation.

---

## ✨ Key Features

### 📘 Content Extraction
- Upload PDFs and automatically extract clean text
- Remove headers, footers, and unwanted content
- Split into chunks for vector embedding

### 📝 Smart Lecture Notes Generator
Converts chapters into teacher-friendly lecture notes with:
- **Overview** - Chapter introduction
- **Key Concepts** - Main topics covered
- **Learning Outcomes** - What students will learn
- **Definitions** - Important terms explained
- **Diagram Explanations** - Visual concepts described in text

### ⚡ Advanced Quiz Generator
Generate multiple question types:
- **MCQ** (Multiple Choice Questions)
- **Fill-in-the-blanks**
- **True/False**
- **Short Answer Questions**
- **Long Answer Questions**
- **HOTS** (Higher Order Thinking Skills)

Difficulty levels: **Easy / Medium / Hard**

### 🎒 Homework Generator
- Automated homework sets
- Practice problem worksheets
- Mixed difficulty levels
- Answer keys included

### 💬 Offline RAG Chatbot
Teachers can ask:
- "Explain the concept of photosynthesis."
- "Generate 5 more medium-level MCQs on this topic."
- "Give real-life examples of Newton's laws."

**Powered by:** FAISS + Sentence Transformers + Mistral GGUF

### 📤 Export & Download
Export all materials as:
- **PDF**
- **DOCX**
- **TXT**

---

## 🏛️ System Architecture

```
┌─────────────────────────────┐
│        User (Teacher)       │
└──────────────┬──────────────┘
               │
               ▼
    ┌─────────────────────────┐
    │    Streamlit UI         │
    └──────────────┬──────────┘
                   │
                   ▼
    ┌────────────────────────────────────┐
    │   Document Processing              │
    │ (PDF Reader → Cleaner → Chunker)   │
    └──────────────┬─────────────────────┘
                   │ chunks
                   ▼
    ┌────────────────────────────────────┐
    │    Vector Store (FAISS)            │
    │ Embedding: sentence-transformers   │
    └──────────────┬─────────────────────┘
                   │ relevant chunks
                   ▼
    ┌────────────────────────────────────┐
    │   Local LLM (Mistral 7B GGUF)      │
    │ Summarizer | Quiz Gen | Notes Gen  │
    └──────────────┬─────────────────────┘
                   │ output
                   ▼
    ┌────────────────────────────────────┐
    │   Final Teaching Output            │
    │ Notes / Quiz / Homework / PDF      │
    └────────────────────────────────────┘
```

---

## 🛠️ Tech Stack

### Backend
- **Python 3.8+**
- **llama-cpp-python** - Local LLM inference
- **sentence-transformers** - Text embeddings
- **FAISS** - Vector database
- **PyPDF2 / pypdf** - PDF extraction
- **python-docx** - DOCX export
- **reportlab** - PDF generation
- **NLTK** - Optional NLP utilities

### Frontend
- **Streamlit** - Web UI framework

### AI Model
- **Mistral-7B-Instruct-v0.1.Q4_K_M.gguf** - Offline LLM (4-bit quantized)

---

## 📦 Installation & Setup

### 1. Prerequisites
- Python 3.8+
- 8GB+ RAM (recommended)
- Download Mistral 7B GGUF model from HuggingFace

### 2. Clone/Create Project
```bash
cd E:\PROJECTT
mkdir AI_Classroom_Assistant
cd AI_Classroom_Assistant
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Download Model
Download from: [https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.1-GGUF](https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.1-GGUF)

Recommended file: `mistral-7b-instruct-v0.1.Q4_K_M.gguf`

Save to: `models/mistral-7b-instruct-v0.1.Q4_K_M.gguf`

### 5. Run the Application
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## 🎓 Core Modules

### 1. **pdf_extractor.py**
- Extract text from PDFs
- Clean unwanted content
- Chunk text for embeddings

### 2. **vectorstore.py**
- Build FAISS index
- Retrieve relevant chunks
- RAG pipeline

### 3. **notes_generator.py**
- Generate structured lecture notes
- Extract key concepts
- Create learning outcomes

### 4. **quiz_generator.py**
- MCQ generation
- Multiple question types
- Difficulty level selection
- Answer keys

### 5. **homework_generator.py**
- Create homework worksheets
- Practice problems
- Mixed difficulty levels

### 6. **rag_chatbot.py**
- Answer teacher questions
- Context-aware responses
- Document Q&A

### 7. **export_manager.py**
- Export to PDF
- Export to DOCX
- Export to TXT

### 8. **llama_model.py**
- Initialize Mistral 7B GGUF
- Manage LLM inference
- Handle fallbacks

### 9. **utils.py**
- Utility functions
- Text processing
- Helper methods

---

## 📝 Usage Examples

### Generate Lecture Notes
1. Upload a chapter PDF
2. Click "📝 Generate Lecture Notes"
3. View structured notes with key concepts, learning outcomes, and definitions
4. Download as PDF/DOCX/TXT

### Create Quiz
1. Specify question type (MCQ, Fill-blank, True/False, etc.)
2. Select difficulty level (Easy/Medium/Hard)
3. Specify number of questions
4. Get quiz with answer key
5. Download and use in class

### Generate Homework
1. Upload chapter
2. Specify number of questions
3. Select mix of difficulty levels
4. Get homework sheet with answers
5. Share with students

### Ask Questions (Chatbot)
- "Explain photosynthesis in simple terms"
- "Generate 5 HOTS questions on this topic"
- "What are real-world applications of this concept?"

---

## 🧪 Future Enhancements

- 📊 Convert notes to PowerPoint slides
- 🎤 Voice input for teachers
- 🖼️ OCR for handwritten notes
- 📚 Multi-chapter/textbook support
- 🔊 Offline TTS (Text-to-Speech)
- 🎨 Rich formatting & templates
- 📱 Mobile app version
- 🌐 Multi-language support

---

## ⚠️ Important Notes

1. **Model Download Required:** The Mistral 7B GGUF model (~4GB) must be manually downloaded and placed in the `models/` folder
2. **First Run:** Model loading takes 30-60 seconds on first initialization
3. **Privacy:** All processing happens locally - no data sent to external servers
4. **Internet:** Not required once model is downloaded

---

## 📄 Project Structure

```
AI_Classroom_Assistant/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── latest_document.txt
├── embeddings/
│   ├── vectordb.index
│   ├── vectordb_embeddings.npy
│   └── vectordb_texts.pkl
├── models/
│   └── mistral-7b-instruct-v0.1.Q4_K_M.gguf
├── output/
│   ├── lecture_notes/
│   ├── quizzes/
│   ├── homework/
│   └── exports/
└── modules/
    ├── pdf_extractor.py
    ├── vectorstore.py
    ├── notes_generator.py
    ├── quiz_generator.py
    ├── homework_generator.py
    ├── rag_chatbot.py
    ├── export_manager.py
    ├── llama_model.py
    └── utils.py
```

---

## 👨‍💼 For Teachers

This tool is designed to:
- **Save Time:** Automate material creation
- **Improve Quality:** AI-powered content generation
- **Ensure Consistency:** Structured formats
- **Enable Offline Use:** No internet needed
- **Maintain Privacy:** All data stays local

---

## 📜 License

This project is provided as-is for educational purposes.

---

## 📞 Support

For issues or feature requests, please create an issue in the project repository.

---

**Created with ❤️ for Teachers** 👨‍🏫👩‍🏫

