# 🎓 ClassroomGPT – AI Assistant for Teachers (Offline)

> **Generate professional teaching materials instantly. 100% Offline. Lightning-fast. No subscriptions.**

A powerful local AI tool that helps teachers instantly generate high-quality lecture notes, quizzes, homework, and teaching materials — **completely offline** and **in seconds**!

## 🎯 Why ClassroomGPT?

Teachers spend **2-5 hours daily** on lesson planning and material creation. ClassroomGPT reduces this to **minutes** by leveraging AI to automate content generation.

### The Problem
- ⏱️ Hours spent on repetitive content creation
- 🌐 Most AI tools require internet access
- 🔒 Privacy concerns with cloud-based solutions
- 💰 High subscription costs
- 📚 Manual effort for every class

### The Solution
✅ AI-powered generation in **<5 seconds**  
✅ **100% offline** - No internet needed  
✅ **100% private** - Data stays local  
✅ **Free forever** - No subscriptions  
✅ **Professional quality** - Publication-ready materials  

---

## ✨ Core Features

### 📝 **Smart Lecture Notes Generator**
Generate structured, teacher-friendly notes:
- Short format (200-300 words)
- Medium format (300-400 words)
- Detailed format (500+ words)
- Learning outcomes (Bloom's taxonomy)
- Key concepts & definitions
- Chapter summaries

### ⚡ **Advanced Quiz Generator** (6 Question Types)
Multiple question formats with 3 difficulty levels:
- **MCQ** - Multiple Choice Questions
- **Fill-in-the-Blank** - Completion questions
- **True/False** - Boolean questions
- **Short Answer** - 1-2 sentence responses
- **Long Answer** - 200-300 word essays
- **HOTS** - Higher Order Thinking Skills

Each with: Easy / Medium / Hard difficulty

### 🎒 **Homework & Worksheets**
Generate complete homework solutions:
- Mixed-difficulty homework sets
- Practice worksheets with solutions
- Revision notes
- Auto-generated glossaries
- Answer keys included

### 💬 **AI Chatbot (RAG-Powered)**
Ask intelligent questions about your content:
- Document Q&A with context awareness
- Concept explanations (3 levels)
- Real-world examples
- Common misconceptions
- Teaching tips
- Discussion questions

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

