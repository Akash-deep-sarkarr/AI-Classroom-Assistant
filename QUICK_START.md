# 🚀 ClassroomGPT Quick Start Guide

## Get Started in 5 Minutes ⚡

### ✅ Prerequisites
- Python 3.8 or higher
- 8GB RAM minimum
- 8GB disk space
- Internet (for one-time model download only)

---

## 📋 Installation Steps

### **Step 1: Install Python Dependencies** (2 minutes)

```bash
cd E:\PROJECTT\AI_Classroom_Assistant
pip install -r requirements.txt
```

### **Step 2: Download AI Model** (One-time, ~15 minutes)

**File:** `mistral-7b-instruct-v0.1.Q4_K_M.gguf` (~4GB)

**Download from:** https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.1-GGUF

**Steps:**
1. Go to the link above
2. Click on the file name
3. Download to your computer
4. Move to: `E:\PROJECTT\AI_Classroom_Assistant\models\`

**Result:** Should have `models/mistral-7b-instruct-v0.1.Q4_K_M.gguf` (~4GB)

### **Step 3: Run the Application** (1 minute)

```bash
cd E:\PROJECTT\AI_Classroom_Assistant
streamlit run app.py --server.port 8502
```

### **Step 4: Open Browser** (Immediate)

Click or paste into browser:
```
http://localhost:8502
```

---

## 🎯 Your First Use

### **1. Upload a Document** (30 seconds)
- Click "Upload Document" in sidebar
- Select any PDF or TXT file
- Wait for processing (5-30 seconds)

### **2. Generate Materials** (5-15 seconds)
- Go to any tab (Notes, Quiz, Homework, Chatbot)
- Click "Generate"
- Get instant results! ⚡

### **3. Export Your Work** (2-3 seconds)
- Go to "Export" tab
- Choose format (PDF/DOCX/TXT)
- Download!

---

## 📚 Example Workflow

**Scenario:** You have a Biology chapter on Photosynthesis

1. **Upload:** Chapter PDF
2. **Generate:** 
   - Lecture notes (10-15s)
   - 5 MCQ questions (8-12s)
   - Homework set (5-8s)
3. **Ask:** Chatbot questions
4. **Export:** All as PDF
5. **Use:** In your class!

**Total time: ~3 minutes** ⚡

---

## ⚙️ System Check

Before running, verify everything is set up:

```bash
cd E:\PROJECTT\AI_Classroom_Assistant
python verify_setup.py
```

Should show: ✅ All checks passed!

---

## 🆘 Troubleshooting

### "Module not found" error
```bash
pip install -r requirements.txt
```

### "Model not found" error
1. Check if file exists: `models/mistral-7b-instruct-v0.1.Q4_K_M.gguf`
2. Download from HuggingFace if missing
3. Restart application

### Slow performance
- Close other applications
- Ensure 8GB+ RAM available
- First generation is slowest (model loading)

## Your First Teaching Material (5 minutes)

### Example Workflow

1. **Upload a Document**
   - Click sidebar "Upload Document"
   - Select any PDF or TXT file (example: science chapter, textbook section)

2. **Generate Lecture Notes**
   - Go to "📝 Lecture Notes" tab
   - Select "Medium" difficulty
   - Click "🚀 Generate Lecture Notes"
   - View structured notes with learning outcomes and key concepts

3. **Create a Quiz**
   - Go to "⚡ Quiz Generator" tab
   - Select "MCQ" and "True/False"
   - Set difficulty to "Medium"
   - Set 10 questions
   - Click "🎯 Generate Quiz"
   - View formatted questions with answers

4. **Generate Homework**
   - Go to "🎒 Homework" tab
   - Select "Homework Set"
   - Set 15 questions
   - Click "📚 Generate"
   - View mixed difficulty homework with answers

5. **Export Your Work**
   - Go to "📤 Export" tab
   - Select PDF format
   - Check "Lecture Notes" and "Quiz"
   - Click "📥 Generate & Download"
   - File saved to `output/` folder

---

## Key Features at a Glance

### 📝 Lecture Notes
```
Generated output includes:
✅ Overview (1-3 paragraphs)
✅ Key Concepts (with definitions)
✅ Learning Outcomes (5-6 objectives)
✅ Important Terms (glossary)
✅ Summary
```

### ⚡ Quiz Generator
```
Question Types:
✅ MCQ (Multiple Choice)
✅ Fill-in-the-Blank
✅ True/False
✅ Short Answer
✅ Long Answer
✅ HOTS (Higher Order Thinking)

Difficulty: Easy, Medium, Hard
Answer Keys: Automatically included
```

### 🎒 Homework Generator
```
Generates:
✅ Mixed difficulty homework sets
✅ Practice worksheets
✅ Revision notes
✅ Term glossary
✅ Answer keys
```

### 💬 Chatbot
```
Ask questions like:
✅ "Explain photosynthesis"
✅ "Give real-world examples"
✅ "What are common mistakes?"
✅ "Generate discussion questions"
```

### 📤 Export Options
```
Formats:
✅ PDF (formatted, professional)
✅ DOCX (editable in Word)
✅ TXT (plain text)

Combine:
✅ Multiple materials in one file
✅ Answer keys
✅ Cover pages
```

---

## Troubleshooting

### Model doesn't load
```
Error: "Failed to load Llama model"
Solution:
1. Check file path: models/mistral-7b-instruct-v0.1.Q4_K_M.gguf
2. Verify file size: should be ~4GB
3. Check disk space: need 8GB free
```

### Out of memory error
```
Error: "CUDA out of memory" or "Allocation failed"
Solution:
1. Close other applications
2. Reduce n_gpu_layers in llama_model.py to 10
3. Use shorter documents (<3000 words)
```

### Generation is very slow
```
Slow response (>5 minutes)
Normal for:
- First run (model loading): 60-90 seconds
- Long documents: 3-5 minutes
- CPU-only systems: 2-3 minutes per task

Speed up:
1. Use shorter documents
2. Add GPU support (see SETUP_GUIDE.md)
3. Reduce max_tokens parameter
```

### PDF extraction fails
```
Error: "Error processing file"
Common causes:
- PDF is encrypted/password protected
- PDF is scanned image (needs OCR)
- Corrupted file

Solutions:
- Use a different PDF
- Convert PDF to TXT first
- Check file integrity
```

---

## Example Materials Generated

### Sample Lecture Notes Output
```
📘 LECTURE NOTES: Photosynthesis

OVERVIEW:
Photosynthesis is the process by which plants convert light energy 
into chemical energy stored in glucose molecules...

KEY CONCEPTS:
1. Light Reactions: Occur in thylakoid membranes, produce ATP and NADPH
2. Calvin Cycle: Occurs in stroma, produces glucose from CO2
3. Chlorophyll: Pigment that absorbs light energy

LEARNING OUTCOMES:
- Understand the two main stages of photosynthesis
- Explain the role of chlorophyll and light absorption
- Describe the products and reactants of photosynthesis

IMPORTANT DEFINITIONS:
- Photosynthesis: Process converting light to chemical energy
- Chloroplast: Organelle where photosynthesis occurs
- Stroma: Fluid-filled space inside chloroplast
```

### Sample Quiz Output
```
📝 QUIZ: Photosynthesis

Q1: Which part of the plant is primarily responsible for photosynthesis?
A. Roots
B. Leaves ✓
C. Stem
D. Flowers
Answer: B

Q2: True or False: Photosynthesis requires both light and darkness
Answer: False

Q3: Fill in the blank: 
The green pigment in plants is called ____
Answer: Chlorophyll
```

### Sample Homework Output
```
🎒 HOMEWORK: Photosynthesis

EASY LEVEL:
Q1: Define photosynthesis
Answer: Process by which plants use light energy to produce glucose...

Q2: Name two products of photosynthesis
Answer: Glucose and oxygen

MEDIUM LEVEL:
Q3: Explain why plants appear green
Answer: Chlorophyll absorbs blue and red light but reflects green...

HARD LEVEL:
Q4: Why is photosynthesis considered the foundation of most ecosystems?
Answer: [Detailed answer about energy flow, primary production...]
```

---

## Tips for Best Results

### Document Quality
- ✅ Use clear, well-structured documents
- ✅ Remove images if they cause extraction issues
- ✅ 2,000-5,000 words per generation is optimal
- ✅ Multiple short uploads better than one long upload

### Generation Quality
- ✅ Verify AI output before using with students
- ✅ Edit as needed for accuracy
- ✅ Customize prompts for specific topics
- ✅ Use RAG chatbot for clarification

### Export Quality
- ✅ PDF for professional handouts
- ✅ DOCX for further editing
- ✅ Always review before distribution

### Prompt Customization
Edit in respective module files:
- `modules/notes_generator.py` - Note prompts
- `modules/quiz_generator.py` - Quiz prompts
- `modules/homework_generator.py` - Homework prompts
- `modules/rag_chatbot.py` - Chatbot prompts

---

## Common Use Cases

### 1. Preparation for Class Tomorrow
```
1. Upload textbook chapter (5 min)
2. Generate lecture notes (2 min)
3. Generate quiz (2 min)
4. Export as PDF (1 min)
Total: 10 minutes
```

### 2. Create Assignment Package
```
1. Generate homework (2 min)
2. Generate answer key (1 min)
3. Generate revision notes (1 min)
4. Export all to DOCX (1 min)
Total: 5 minutes
```

### 3. Prepare for Exam
```
1. Upload all chapters (5 min)
2. Generate comprehensive quiz with HOTS (5 min)
3. Generate study guide with glossary (3 min)
4. Export as PDF for students (1 min)
Total: 14 minutes
```

### 4. Create Study Materials
```
1. Upload chapter (3 min)
2. Generate revision notes (1 min)
3. Generate discussion questions (1 min)
4. Generate practice worksheet (2 min)
5. Export as DOCX (1 min)
Total: 8 minutes
```

---

## System Information

### First Run
- Model loading: 60-90 seconds
- Initial setup complete ✓
- Subsequent runs: 30-60 seconds per task

### Performance
- Minimum: 4GB RAM, 2-core CPU (slow)
- Recommended: 16GB RAM, 8-core CPU (good)
- Optimal: 32GB RAM, 16-core CPU + GPU (fast)

### Storage
```
Total disk usage:
- Model file: ~4GB
- Dependencies: ~2GB
- Output files: Variable (~100MB for 10 exports)
Total: ~6GB minimum
```

---

## Need Help?

### Documentation Files
- `README.md` - Project overview
- `SETUP_GUIDE.md` - Detailed setup & troubleshooting
- `DEVELOPER_GUIDE.md` - Technical documentation

### Quick Debug
1. Check console for error messages
2. Verify model file exists: `models/mistral-7b-instruct-v0.1.Q4_K_M.gguf`
3. Check available disk space: `dir` (Windows) or `df -h` (Linux/Mac)
4. Monitor RAM usage while running

### Get More Info
```bash
# Check Python version
python --version

# Check installed packages
pip list | grep -E "streamlit|llama|faiss"

# Check model file
dir models/

# Check output folder
dir output/
```

---

## What's Next?

### Explore Features
- [ ] Try all 6 question types
- [ ] Experiment with difficulty levels
- [ ] Test export formats
- [ ] Use RAG chatbot for complex questions

### Customize System
- [ ] Edit prompts in modules for your style
- [ ] Adjust model parameters for your hardware
- [ ] Create custom question templates

### Share with Others
- [ ] Export comprehensive study packs
- [ ] Share generated materials with students
- [ ] Collect feedback for improvements

---

## Keyboard Shortcuts (Streamlit)

- `C` - Clear cache
- `R` - Rerun app
- `V` - View Python errors

---

## Remember

✅ **All processing is local** - No data leaves your computer  
✅ **Offline capable** - Works without internet (after setup)  
✅ **Free forever** - No licensing costs  
✅ **Fast iteration** - Generate materials in minutes  
✅ **Teacher-friendly** - Designed specifically for educators  

---

**Happy Teaching! 👨‍🏫👩‍🏫**

Ready to save hours of preparation? Start now! 🚀

