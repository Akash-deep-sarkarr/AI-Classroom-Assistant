# 🧠 AI Classroom Assistant - Complete Developer Documentation

## Project Overview

**AI Classroom Assistant** is an offline, AI-powered teaching tool designed to help teachers rapidly generate high-quality teaching materials including lecture notes, quizzes, homework, and more.

**Key Features:**
- 📝 Smart Lecture Notes Generator
- ⚡ Advanced Quiz Generator (MCQ, Fill-blank, True/False, HOTS)
- 🎒 Homework & Worksheet Generator
- 💬 RAG-based Offline Chatbot
- 📤 Export to PDF/DOCX/TXT
- 🔒 Completely Offline & Private

---

## Technology Stack

### Core Components
| Component | Technology | Purpose |
|-----------|-----------|---------|
| **UI Framework** | Streamlit 1.28.1 | Web interface |
| **LLM** | Mistral 7B GGUF | Local inference |
| **LLM Runtime** | llama-cpp-python | GGUF model execution |
| **Vector DB** | FAISS | Semantic search |
| **Embeddings** | sentence-transformers | Text vectorization |
| **PDF Processing** | PyPDF2 | PDF extraction |
| **Doc Export** | python-docx | DOCX file generation |
| **PDF Export** | reportlab | PDF file generation |
| **Data Processing** | pandas, numpy | Numerical operations |
| **NLP Utils** | nltk | Text processing |

### System Requirements
- **Python:** 3.8+
- **RAM:** 8GB minimum (16GB+ recommended)
- **Disk:** 8GB (4GB for model + 4GB for dependencies)
- **OS:** Windows, macOS, Linux

---

## Architecture & Design

### System Architecture

```
┌─────────────────────────────────────────────┐
│         Streamlit Web Interface             │
│  (Tabs: Notes, Quiz, Homework, Chatbot)    │
└────────────────┬────────────────────────────┘
                 │
    ┌────────────┴────────────┬──────────────┐
    ▼                         ▼              ▼
┌──────────────┐    ┌──────────────────┐  ┌──────────────┐
│   PDF/TXT    │    │  Vectorstore &   │  │ Export       │
│   Extractor  │    │  RAG Pipeline    │  │ Manager      │
├──────────────┤    ├──────────────────┤  ├──────────────┤
│ pdf_extract  │    │ vectorstore.py   │  │ export_mgr   │
│ clean_text   │    │ rag_chatbot.py   │  │ PDF/DOCX/TXT │
│ chunk_text   │    │ FAISS Index      │  └──────────────┘
└──────────────┘    │ Embeddings       │
                    └──────┬───────────┘
                           │
    ┌──────────────────────┼──────────────────────┐
    ▼                      ▼                      ▼
┌──────────────┐   ┌──────────────────┐  ┌──────────────┐
│ Notes        │   │ Quiz Generator   │  │ Homework     │
│ Generator    │   ├──────────────────┤  │ Generator    │
├──────────────┤   │ MCQ              │  ├──────────────┤
│ gen_notes    │   │ Fill-blank       │  │ homework_set │
│ gen_outcomes │   │ True/False       │  │ worksheet    │
│ gen_concepts │   │ Short Answer     │  │ revision     │
│ gen_summary  │   │ Long Answer      │  │ glossary     │
└──────────────┘   │ HOTS             │  └──────────────┘
                   └──────────────────┘
                          │
                          ▼
                   ┌──────────────────┐
                   │ Mistral 7B GGUF  │
                   │ (llama_model.py) │
                   └──────────────────┘
```

### Data Flow

```
Upload PDF/TXT
      │
      ▼
Extract & Clean Text
      │
      ├─────────────┬──────────────┬──────────┐
      ▼             ▼              ▼          ▼
    Save        Build         Chunk Text   Store Path
    Raw Text    Vectorstore
      │             │              │
      └─────────────┴──────────────┘
                    │
          ┌─────────┴────────┐
          │                  │
      Generate           Query
      Materials          Questions
          │                  │
          ├──────────────────┤
          │                  │
      LLM Inference + RAG Retrieval
          │
          ▼
      Output (Notes/Quiz/HW/etc)
          │
          ▼
      Export (PDF/DOCX/TXT)
```

---

## Module Documentation

### 1. `llama_model.py` - LLM Interface

**Purpose:** Manages Mistral 7B GGUF model initialization and inference

**Key Functions:**
```python
generate_llm_response(prompt, max_tokens=512, temperature=0.7) -> str
```

**Configuration:**
```python
Llama(
    model_path="models/mistral-7b-instruct-v0.1.Q4_K_M.gguf",
    n_ctx=8192,              # Max context tokens
    n_threads=8,             # CPU threads
    n_gpu_layers=20,         # GPU acceleration layers
    verbose=False
)
```

**Features:**
- Graceful fallback if model unavailable
- Error handling for inference failures
- Support for temperature and token controls

---

### 2. `pdf_extractor.py` - Document Processing

**Purpose:** Extract, clean, and prepare documents for embedding

**Key Functions:**
```python
extract_text_from_pdf(pdf_path) -> str
clean_text(text) -> str
chunk_text(text, chunk_size=1000, overlap=100) -> List[str]
extract_and_process_pdf(pdf_path) -> Tuple[str, List[str]]
get_chapter_summary(text) -> str
```

**Features:**
- PDF to text extraction using PyPDF2
- Removes headers/footers/copyright notices
- Overlapping chunks for better RAG retrieval
- Summary extraction from key sentences

---

### 3. `vectorstore.py` - Vector Database & RAG

**Purpose:** Embedding generation and semantic search

**Key Functions:**
```python
build_vectorstore(texts, index_path="embeddings/vectordb") -> None
retrieve_relevant_chunks(query, k=3, score_threshold=0.3) -> List[str]
clear_vectorstore(index_path) -> None
```

**Architecture:**
- **Primary:** FAISS IndexFlatL2 for efficient similarity search
- **Fallback:** Numpy cosine similarity if FAISS unavailable
- **Embeddings:** sentence-transformers `multi-qa-MiniLM-L6-cos-v1`

**Files Created:**
- `vectordb.index` - FAISS index
- `vectordb_embeddings.npy` - Numpy embeddings (fallback)
- `vectordb_texts.pkl` - Pickled text chunks

---

### 4. `notes_generator.py` - Lecture Notes

**Purpose:** Generate structured lecture notes from chapters

**Key Functions:**
```python
generate_lecture_notes(content, document_length="medium") -> str
generate_learning_outcomes(content, count=5) -> List[str]
generate_key_concepts(content, count=5) -> Dict[str, str]
generate_definitions(content, count=5) -> Dict[str, str]
generate_summary(content, style="concise") -> str
```

**Output Formats:**
- Short (200-300 words)
- Medium (300-400 words)
- Detailed (500+ words)

**Summary Styles:**
- Concise - 2-3 paragraphs
- Detailed - 5-6 paragraphs with subheadings
- Points - 8-10 bullet points

---

### 5. `quiz_generator.py` - Quiz & Questions

**Purpose:** Generate multiple types of quiz questions

**Key Functions:**
```python
generate_mcq_questions(content, count=10, difficulty="medium") -> List[Dict]
generate_fill_blanks(content, count=8, difficulty="medium") -> List[Dict]
generate_truefalse(content, count=8, difficulty="medium") -> List[Dict]
generate_short_answer(content, count=6, difficulty="medium") -> List[Dict]
generate_long_answer(content, count=4) -> List[Dict]
generate_hots_questions(content, count=5) -> List[Dict]
combine_question_bank(content, include_*) -> Dict[str, List]
```

**Question Types:**
1. **MCQ** - Multiple Choice Questions (4 options)
2. **Fill-Blank** - Fill-in-the-blank sentences
3. **True/False** - Boolean statements
4. **Short Answer** - 1-2 sentence answers
5. **Long Answer** - 200-300 word essay questions
6. **HOTS** - Higher Order Thinking Skills (Analysis/Evaluation/Creation)

**Difficulty Levels:**
- Easy - Basic foundational questions
- Medium - Understanding & application
- Hard - Critical thinking & analysis

---

### 6. `homework_generator.py` - Homework & Worksheets

**Purpose:** Create homework sets and practice materials

**Key Functions:**
```python
generate_homework_set(content, total_questions=15, 
                     easy_ratio=0.33, medium_ratio=0.33, hard_ratio=0.34)
generate_practice_worksheet(content, question_count=12, with_solutions=True)
generate_revision_notes(content, concise=True) -> str
generate_glossary(content, term_count=20) -> Dict[str, str]
generate_question_variations(base_question, content, count=3) -> List[str]
```

**Features:**
- Mixed difficulty homework sets
- Worksheets with answer keys
- Revision notes for quick study
- Terminology glossary
- Question variation generation

---

### 7. `rag_chatbot.py` - Interactive Q&A

**Purpose:** Answer questions using document context (RAG)

**Key Functions:**
```python
chatbot_respond(question, k=4, score_threshold=0.2) -> str
generate_examples(question, content, count=2) -> List[str]
explain_concept(concept, content, level="intermediate") -> str
generate_quick_tips(content, topic=None, count=5) -> List[str]
generate_common_mistakes(content, count=5) -> Dict[str, str]
generate_discussion_questions(content, count=5) -> List[str]
get_chapter_summary_for_teacher(content) -> str
```

**Features:**
- Context-aware responses using RAG
- Concept explanations at different levels (simple/intermediate/advanced)
- Real-world examples generation
- Common misconception identification
- Teaching tips for instructors
- Discussion question generation

---

### 8. `export_manager.py` - File Export

**Purpose:** Export materials to PDF, DOCX, and TXT formats

**Key Functions:**
```python
export_to_txt(content, filename=None, include_title=True) -> str
export_to_docx(content, filename=None, include_cover=True) -> str
export_to_pdf(content, filename=None, include_cover=True) -> str
create_quiz_answer_key(quiz_data, filename=None, format="txt") -> str
create_combined_material(notes, summary, quiz_data, homework_data, ...) -> str
list_exported_files() -> List[str]
```

**Features:**
- Multiple export formats
- Cover pages and formatting
- Combined material export
- Answer key generation
- File organization in output/ folder

---

### 9. `utils.py` - Utility Functions

**Purpose:** Common text processing and file utilities

**Key Functions:**
```python
clean_text(text) -> str
extract_sentences(text, min_length=20) -> List[str]
extract_paragraphs(text, min_length=50) -> List[str]
truncate_text(text, max_length, suffix="...") -> str
get_text_statistics(text) -> dict
create_directory_if_not_exists(directory) -> bool
save_text_file(content, filepath) -> bool
read_text_file(filepath) -> str
format_text_for_display(text, max_lines=None) -> str
highlight_key_terms(text, terms) -> str
generate_slug(text, max_length=50) -> str
count_tokens_estimate(text) -> int
split_into_pages(text, words_per_page=250) -> List[str]
compare_texts(text1, text2) -> dict
```

---

### 10. `app.py` - Main Application

**Purpose:** Streamlit web interface orchestrating all features

**Sections:**
1. **Lecture Notes Tab**
   - Generate lecture notes (Short/Medium/Detailed)
   - Learning outcomes
   - Key concepts
   - Chapter summary

2. **Quiz Generator Tab**
   - Select question types
   - Difficulty levels
   - Generate question banks

3. **Homework Tab**
   - Homework sets with mixed difficulty
   - Practice worksheets
   - Revision notes
   - Glossary generation

4. **Chatbot Tab**
   - Real-time Q&A about document
   - Common mistakes identification
   - Discussion questions
   - Teaching tips

5. **Analytics Tab**
   - Document statistics
   - Word/character counts
   - Sentence/paragraph analysis

6. **Export Tab**
   - Multi-format export (PDF/DOCX/TXT)
   - Combined material generation
   - Answer key generation

---

## Key Design Patterns

### 1. Graceful Degradation
```python
# If dependency not available, use fallback
try:
    from sentence_transformers import SentenceTransformer
    HAVE_SENT_TRANSFORMERS = True
except:
    # Use basic hash-based embedder
    embed_model = _BasicEmbedder()
```

### 2. Context Window Management
```python
# Truncate to fit model's context
max_chars = 3500
if len(content) > max_chars:
    content = content[:max_chars] + "\n[... truncated ...]"
```

### 3. RAG Pipeline
```python
# Retrieve relevant context before generation
context = retrieve_relevant_chunks(question, k=4)
prompt = f"Context: {context}\n\nQuestion: {question}"
answer = generate_llm_response(prompt)
```

### 4. Modular Generation
```python
# Each content type is independent
lecture_notes = generate_lecture_notes(doc)
quiz = generate_mcq_questions(doc)
homework = generate_homework_set(doc)
# Can be combined or exported individually
```

---

## Configuration & Customization

### Model Parameters (llama_model.py)
```python
n_ctx=8192              # Increase for longer context
n_threads=8             # Match your CPU cores
n_gpu_layers=20         # Adjust for GPU availability
temperature=0.6         # Lower = deterministic, Higher = creative
max_tokens=1500         # Limit generation length
```

### Vector Search Parameters (vectorstore.py)
```python
k=4                     # Number of chunks to retrieve
score_threshold=0.3     # Minimum similarity score
```

### Chunk Parameters (pdf_extractor.py)
```python
chunk_size=1000         # Characters per chunk
overlap=100             # Overlap between chunks
```

### Generation Parameters (each generator)
```python
max_chars=3500          # Max input to model
temperature=0.6         # Generation randomness
max_tokens=1500         # Max output length
```

---

## Error Handling

### Model Loading Errors
```python
try:
    llm = Llama(model_path=MODEL_PATH, ...)
except Exception as e:
    llm = None
    warnings.warn(f"Failed to load model: {e}")
```

### File I/O Errors
```python
try:
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()
except Exception as e:
    print(f"Error reading file: {e}")
    return ""
```

### RAG Retrieval Errors
```python
context_chunks = retrieve_relevant_chunks(query)
if not context_chunks:
    return "❌ No relevant information found"
```

---

## Performance Optimization

### 1. Reduce Model Size
- Current: Mistral 7B Q4_K_M (~4GB)
- Alternative: Mistral 7B Q2_K (~3GB, faster but lower quality)

### 2. Reduce Context Window
```python
n_ctx=2048  # Instead of 8192
```

### 3. Use CPU Threads Wisely
```python
n_threads=4  # Lower for faster response (less parallel)
```

### 4. Batch Processing
```python
# Process multiple documents in sequence
for doc in documents:
    text = extract_text(doc)
    materials = generate_all_materials(text)
```

### 5. Cache Results
```python
# Store generated content to avoid regeneration
if cached_quiz:
    return cached_quiz
```

---

## Testing & Quality Assurance

### Manual Testing Checklist
- [ ] PDF upload and extraction
- [ ] Text chunking and embedding
- [ ] Lecture notes generation (all 3 lengths)
- [ ] Quiz generation (all 6 types)
- [ ] Homework set with mixed difficulty
- [ ] Chatbot Q&A functionality
- [ ] Export to PDF/DOCX/TXT
- [ ] Offline functionality (no internet)

### Unit Tests (Can Be Added)
```python
def test_pdf_extraction():
    text = extract_text_from_pdf("test.pdf")
    assert len(text) > 0

def test_text_chunking():
    chunks = chunk_text("sample text", chunk_size=10)
    assert all(len(c) <= 10 for c in chunks)

def test_embedding_generation():
    embeddings = embed_model.encode(["test"], convert_to_numpy=True)
    assert embeddings.shape == (1, 768)
```

---

## Deployment Considerations

### Local Development
```bash
streamlit run app.py
```

### Production Deployment
- Use `streamlit==1.28.1` (pinned version)
- Add authentication if needed
- Use reverse proxy (Nginx) for security
- Monitor resource usage
- Implement request logging

### Docker Deployment
```dockerfile
FROM python:3.10
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["streamlit", "run", "app.py"]
```

---

## Future Enhancements

### Phase 2 Features
- [ ] PowerPoint slide generation
- [ ] Voice input for teachers
- [ ] OCR for handwritten notes
- [ ] Multi-chapter document support
- [ ] Offline TTS (text-to-speech)

### Phase 3 Features
- [ ] Custom prompt templates
- [ ] Student progress tracking
- [ ] Collaborative editing
- [ ] Mobile app version
- [ ] Multi-language support

---

## Troubleshooting Guide

### Common Issues

**Issue: Model loads slowly**
- **Cause:** First-time model initialization
- **Solution:** Wait 60-90 seconds on first run
- **Prevention:** Load model during app startup

**Issue: "Out of memory"**
- **Cause:** Document too large or insufficient RAM
- **Solution:** Use shorter documents (<5000 words)
- **Prevention:** Monitor system resources

**Issue: Poor quality output**
- **Cause:** Ambiguous prompts or insufficient context
- **Solution:** Clarify prompts, provide more context
- **Prevention:** Test with sample content first

**Issue: PDF extraction fails**
- **Cause:** Encrypted or scanned PDF
- **Solution:** Convert to TXT or use OCR
- **Prevention:** Validate PDF before upload

---

## References & Resources

### Model Documentation
- Mistral AI: https://mistral.ai
- TheBloke/Mistral-7B-Instruct: https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.1-GGUF

### Libraries
- Streamlit: https://streamlit.io
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- FAISS: https://github.com/facebookresearch/faiss
- sentence-transformers: https://www.sbert.net

### Educational Resources
- Bloom's Taxonomy: https://en.wikipedia.org/wiki/Bloom%27s_taxonomy
- HOTS Questions: https://www.edglossary.org/higher-order-thinking-skills/

---

**Last Updated:** December 2024  
**Version:** 1.0.0  
**Status:** Production Ready

