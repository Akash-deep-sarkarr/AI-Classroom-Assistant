# 🧠 AI Classroom Assistant - Setup & Installation Guide

## ✅ Pre-requisites

- **Python 3.8+** (recommended: Python 3.10+)
- **8GB RAM** (minimum; 16GB recommended for faster inference)
- **Windows/macOS/Linux**
- **Internet** (only for initial model download and dependency installation)

## 📦 Installation Steps

### Step 1: Create Project Folder (Already Done)
```
AI_Classroom_Assistant/
```

### Step 2: Install Python Dependencies

Navigate to the project folder and run:

```bash
pip install -r requirements.txt
```

This will install:
- `streamlit` - Web UI framework
- `llama-cpp-python` - Local LLM inference
- `faiss-cpu` - Vector database
- `sentence-transformers` - Text embeddings
- `PyPDF2` - PDF text extraction
- `python-docx` - DOCX file creation
- `reportlab` - PDF generation
- And other dependencies

### Step 3: Download the Mistral 7B GGUF Model

The model file is **NOT included** in the repository (too large ~4GB).

**Download from HuggingFace:**
1. Go to: https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.1-GGUF
2. Download the file: `mistral-7b-instruct-v0.1.Q4_K_M.gguf`
3. Create a `models/` folder in the project root
4. Place the downloaded file there:
   ```
   AI_Classroom_Assistant/models/mistral-7b-instruct-v0.1.Q4_K_M.gguf
   ```

**Alternative (Using wget/curl):**
```bash
# Create models directory
mkdir models

# Download model (this may take several minutes)
# Windows users might need to use a download manager or WSL
cd models
wget https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.1-GGUF/resolve/main/mistral-7b-instruct-v0.1.Q4_K_M.gguf

cd ..
```

### Step 4: Create Required Directories

The application will create these automatically, but you can pre-create them:

```bash
mkdir data
mkdir embeddings
mkdir output
mkdir output/lecture_notes
mkdir output/quizzes
mkdir output/homework
mkdir output/exports
```

### Step 5: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## 🎯 First-Time Usage

1. **Model Loading** (First run only)
   - The first time you run the app, loading the Mistral model will take 30-60 seconds
   - Wait for the console to show "Ready"

2. **Upload a Document**
   - Use the sidebar to upload a PDF or TXT file
   - The app will automatically extract text and prepare embeddings

3. **Generate Materials**
   - Choose from the tabs: Lecture Notes, Quiz, Homework, etc.
   - Customize options and click "Generate"

4. **Export Your Work**
   - Go to the "Export" tab
   - Select format (PDF/DOCX/TXT) and content
   - Click "Generate & Download"

## 🛠️ Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'llama_cpp'"

**Solution:**
```bash
pip install --upgrade llama-cpp-python
```

### Issue: "Model file not found"

**Solution:**
- Ensure the model file is at: `models/mistral-7b-instruct-v0.1.Q4_K_M.gguf`
- Check the file size (should be ~4GB)
- If incomplete, re-download

### Issue: "Out of memory" error

**Solution:**
- Reduce `n_gpu_layers` in `modules/llama_model.py` (line 15)
- Close other applications
- Use a document with less content (truncate manually)

### Issue: PDF extraction not working

**Solution:**
- Try converting PDF to TXT first
- Check if PDF is password-protected
- Some PDFs have scanned images - use OCR tool first

### Issue: Slow generation

**Solution:**
- First run is slow (model loading)
- Reduce number of questions generated
- Use shorter documents (under 5000 words)
- Ensure no other CPU-intensive tasks running

## 📊 System Requirements

### Minimum (Very Slow)
- 4GB RAM
- CPU: Dual-core
- GPU: Not required

### Recommended (Good Performance)
- 16GB RAM
- CPU: 8+ cores
- GPU: Optional (NVIDIA/AMD with CUDA/HIP)

### Optimal
- 32GB+ RAM
- CPU: 16+ cores
- GPU: NVIDIA RTX 3090+ or equivalent

## 🔧 Configuration Options

### In `modules/llama_model.py`:

```python
llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=8192,              # Context window size
    n_threads=8,             # CPU threads (adjust to your CPU)
    n_gpu_layers=20,         # GPU layers (0 = CPU only, higher = more GPU)
    verbose=False            # Set to True for debug info
)
```

### GPU Support

If you have an NVIDIA GPU:
```bash
pip install llama-cpp-python[cuda]
```

For AMD GPU:
```bash
pip install llama-cpp-python[hipblas]
```

## 📁 Project Structure After Setup

```
AI_Classroom_Assistant/
├── app.py                          # Main Streamlit app
├── requirements.txt                # Dependencies
├── README.md                       # Project documentation
├── SETUP_GUIDE.md                 # This file
├── data/
│   └── latest_document.txt        # Uploaded documents
├── embeddings/
│   ├── vectordb.index            # FAISS index
│   ├── vectordb_embeddings.npy   # Numpy embeddings
│   └── vectordb_texts.pkl        # Text chunks
├── models/
│   └── mistral-7b-instruct-v0.1.Q4_K_M.gguf  # [DOWNLOAD REQUIRED]
├── output/
│   ├── lecture_notes/
│   ├── quizzes/
│   ├── homework/
│   └── exports/
└── modules/
    ├── __init__.py
    ├── llama_model.py
    ├── pdf_extractor.py
    ├── vectorstore.py
    ├── notes_generator.py
    ├── quiz_generator.py
    ├── homework_generator.py
    ├── rag_chatbot.py
    ├── export_manager.py
    └── utils.py
```

## 🚀 Advanced Usage

### Change Default Model

To use a different GGUF model:

1. Download from: https://huggingface.co/models?library=gguf
2. Update `MODEL_PATH` in `modules/llama_model.py`

### Batch Processing

Create a script to process multiple documents:

```python
from modules import pdf_extractor, notes_generator

documents = ["doc1.pdf", "doc2.pdf", "doc3.pdf"]

for doc in documents:
    text = pdf_extractor.extract_text_from_pdf(doc)
    notes = notes_generator.generate_lecture_notes(text)
    print(notes)
```

### Custom Prompts

Modify prompts in each module to tailor output:
- `modules/notes_generator.py`
- `modules/quiz_generator.py`
- `modules/homework_generator.py`
- `modules/rag_chatbot.py`

## 📞 Support & Issues

### Common Questions

**Q: Can I use a different model?**  
A: Yes! Download any GGUF model from HuggingFace and update the path in `llama_model.py`

**Q: How do I improve generation quality?**  
A: 
- Use longer documents (more context)
- Adjust temperature in generation functions
- Use "Hard" difficulty for more complex questions

**Q: Can I run multiple sessions?**  
A: Yes, but use different model instances to avoid conflicts

**Q: How long does model inference take?**  
A: Depends on CPU/GPU and content length. Typically 30-90 seconds per generation.

## 🎓 Educational Use Cases

1. **Quick Quiz Generation** - Create practice tests in seconds
2. **Lecture Prep** - Outline key points before class
3. **Homework Assignment** - Auto-generate homework with answer keys
4. **Study Guides** - Create revision notes for students
5. **Concept Explanation** - Use chatbot to explain difficult topics

## ✨ Tips for Best Results

1. **Use quality documents** - Clear, well-structured PDFs work best
2. **Moderate document size** - 2000-5000 words per generation is optimal
3. **Verify AI output** - Always review generated content before using with students
4. **Adjust difficulty** - Mix Easy/Medium/Hard for comprehensive coverage
5. **Use RAG chatbot** - For nuanced explanations about specific topics

## 🔐 Privacy & Security

- ✅ **All processing is local** - No data leaves your computer
- ✅ **No internet required** - After initial setup
- ✅ **No cloud uploads** - Documents stay on your machine
- ✅ **No user tracking** - Completely private
- ⚠️ **Keep model file safe** - It's a large file (~4GB)

## 📝 License

This project is provided as-is for educational purposes.

---

**Happy Teaching! 👨‍🏫👩‍🏫**

For issues or questions, refer to the main README.md file.

