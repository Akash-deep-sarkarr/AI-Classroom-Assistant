# 📥 MODEL DOWNLOAD INSTRUCTIONS

## Download Mistral 7B GGUF Model

The AI Classroom Assistant requires the Mistral 7B Instruct GGUF model to function. This model is **NOT included** in the repository due to its large size (~4GB).

### Step 1: Download the Model File

**Download from HuggingFace:**

👉 **URL:** https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.1-GGUF

**Recommended File:**
- Filename: `mistral-7b-instruct-v0.1.Q4_K_M.gguf`
- Size: ~4GB
- Type: 4-bit quantized (good balance of speed and quality)

**Alternative Options:**
- `mistral-7b-instruct-v0.1.Q2_K.gguf` (~3GB) - Faster but lower quality
- `mistral-7b-instruct-v0.1.Q5_K_M.gguf` (~5GB) - Slower but higher quality
- `mistral-7b-instruct-v0.1.Q6_K.gguf` (~6GB) - Best quality, slowest

### Step 2: Place the Model File

After downloading, place the `.gguf` file in the `models/` folder:

```
AI_Classroom_Assistant/
├── models/
│   └── mistral-7b-instruct-v0.1.Q4_K_M.gguf    ← Place your downloaded file here
├── app.py
├── requirements.txt
└── ...
```

### Step 3: Verify the Model File

```bash
# Check if model file exists and its size
ls -lh models/mistral-7b-instruct-v0.1.Q4_K_M.gguf

# Expected output (approximately):
# -rw-r--r--  1 user  group  3.8G  Dec  4 12:00  mistral-7b-instruct-v0.1.Q4_K_M.gguf
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

---

## Download Methods

### Method 1: Direct Download from HuggingFace (Easiest)

1. Go to: https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.1-GGUF
2. Click on `Files` tab
3. Find `mistral-7b-instruct-v0.1.Q4_K_M.gguf`
4. Click the download icon (⬇️)
5. Save to `AI_Classroom_Assistant/models/` folder

### Method 2: Command Line (Linux/Mac/WSL)

```bash
cd AI_Classroom_Assistant/models
wget https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.1-GGUF/resolve/main/mistral-7b-instruct-v0.1.Q4_K_M.gguf
```

### Method 3: Python Script

```python
import requests
import os

url = "https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.1-GGUF/resolve/main/mistral-7b-instruct-v0.1.Q4_K_M.gguf"
output_path = "models/mistral-7b-instruct-v0.1.Q4_K_M.gguf"

os.makedirs("models", exist_ok=True)

response = requests.get(url, stream=True)
with open(output_path, 'wb') as f:
    for chunk in response.iter_content(chunk_size=8192):
        f.write(chunk)

print(f"✅ Model downloaded to {output_path}")
```

### Method 4: Using Git LFS (If Available)

```bash
git lfs install
git clone https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.1-GGUF
mv Mistral-7B-Instruct-v0.1-GGUF/mistral-7b-instruct-v0.1.Q4_K_M.gguf models/
```

---

## Verify Installation

### Check Model File

```bash
# Windows (PowerShell)
ls -la models/

# Linux/Mac
ls -lh models/
```

You should see:
```
mistral-7b-instruct-v0.1.Q4_K_M.gguf    (~4GB)
```

### Test Model Loading

Run this Python script to verify the model loads correctly:

```python
import sys
sys.path.append('.')
from modules.llama_model import llm, generate_llm_response

if llm:
    print("✅ Model loaded successfully!")
    response = generate_llm_response("Hello, how are you?")
    print(f"Response: {response}")
else:
    print("❌ Model failed to load. Check:")
    print("1. Model file exists at: models/mistral-7b-instruct-v0.1.Q4_K_M.gguf")
    print("2. File size is ~4GB")
    print("3. llama-cpp-python is installed")
```

---

## Troubleshooting Model Download

### Issue: Download is Very Slow

**Solution:**
- Use a download manager (IDM, aria2c, etc.)
- Try downloading at off-peak hours
- Check your internet connection

### Issue: File Appears Corrupted

**Solution:**
- Delete the incomplete file
- Re-download fresh
- Verify file size matches (~4GB)

### Issue: "Model file not found" Error

**Solution:**
1. Verify file path: `models/mistral-7b-instruct-v0.1.Q4_K_M.gguf`
2. Check file exists: `ls models/`
3. Check file size: `du -h models/`
4. Check permissions: Should be readable

### Issue: "Memory Error" During Loading

**Solution:**
1. Ensure you have 8GB+ RAM available
2. Close other applications
3. Restart your computer
4. Try a smaller model (Q2_K or Q3_K)

### Issue: llama-cpp-python Installation Failed

**Solution:**
```bash
# Try upgrading pip first
pip install --upgrade pip

# Install with specific version
pip install llama-cpp-python==0.2.54

# If that fails, try without binary
pip install --no-binary :all: llama-cpp-python
```

---

## System Requirements for Model Loading

| Requirement | Minimum | Recommended | Optimal |
|------------|---------|-------------|---------|
| **RAM** | 4GB | 16GB | 32GB+ |
| **Disk** | 5GB | 10GB | 20GB+ |
| **CPU** | 2 cores | 8 cores | 16+ cores |
| **GPU** | None | Optional | NVIDIA RTX 3060+ |

---

## Model Specifications

### Mistral 7B Q4_K_M (Recommended)

```
Model: Mistral-7B-Instruct-v0.1
Format: GGUF (GPU Universal Format)
Quantization: Q4_K_M (4-bit)
Size: ~3.8GB
Parameters: 7 billion
Context Window: 8K tokens
Performance: Fast + Good quality
Memory: ~6GB during inference
```

### Performance Comparison

| Model | Size | Speed | Quality | Memory |
|-------|------|-------|---------|--------|
| Q2_K | 3.0GB | ⚡⚡⚡ Fastest | ⭐⭐ | 4GB |
| Q3_K | 3.5GB | ⚡⚡ Fast | ⭐⭐⭐ | 5GB |
| **Q4_K_M** | **3.8GB** | **⚡ Good** | **⭐⭐⭐⭐** | **6GB** |
| Q5_K_M | 5.0GB | Medium | ⭐⭐⭐⭐⭐ | 7GB |
| Q6_K | 6.0GB | Slow | ⭐⭐⭐⭐⭐⭐ | 8GB |

---

## Next Steps

1. ✅ Download the model file (~4GB)
2. ✅ Place in `models/` folder
3. ✅ Verify file exists and size is correct
4. ✅ Install dependencies: `pip install -r requirements.txt`
5. ✅ Run application: `streamlit run app.py`

---

## Support

If you encounter issues:

1. Check **SETUP_GUIDE.md** for detailed troubleshooting
2. Review **DEVELOPER_GUIDE.md** for technical details
3. Check console output for error messages
4. Verify all prerequisites are installed

---

**Once you download and place the model file, the application is ready to run!** 🚀

