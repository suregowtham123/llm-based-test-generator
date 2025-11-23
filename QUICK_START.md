# ⚡ Quick Start Guide - 5 Minutes Setup

## 🎯 Complete Setup in 5 Steps

### Step 1: Get HuggingFace Token (2 minutes)

1. Open: [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
2. Click **"New token"**
3. Name it: `qa-automation`
4. Select: **"Read"** access
5. Click **"Generate token"**
6. **Copy** the token (starts with `hf_`)

---

### Step 2: Configure Project (1 minute)

Create `.env` file:

```bash
cd /home/suregowtham/qa
cat > .env << 'EOF'
HUGGINGFACE_TOKEN=PASTE_YOUR_TOKEN_HERE
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
LLM_MODEL=mistralai/Mistral-7B-Instruct-v0.1
EOF
```

**⚠️ Important:** Replace `PASTE_YOUR_TOKEN_HERE` with your actual token!

---

### Step 3: Install Dependencies (1 minute)

```bash
# Option A: Without virtual environment
pip install -r requirements.txt

# Option B: With virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

### Step 4: Verify Setup (30 seconds)

```bash
python3 -c "from config.config import Config; Config.validate(); print('✅ Setup Complete!')"
```

If you see `✅ Setup Complete!` - you're ready!

---

### Step 5: Run Application (30 seconds)

```bash
# Option A: Web UI (Recommended)
streamlit run app.py

# Option B: Command Line
python main.py
```

**Your app will open at:** [http://localhost:8501](http://localhost:8501)

---

## 🎮 First Use

### Using Sample Documents (Already Included)

The project includes sample files:
- `documents/sample_login_spec.txt` - Login feature specification
- `documents/sample_login_page.html` - Sample HTML page

**In the Web UI:**

1. Click **"Build/Rebuild Knowledge Base"** (sidebar)
2. Wait for processing (30-60 seconds first time)
3. See success message ✅

---

### Generate Test Cases

1. Go to **"Generate Test Cases"** tab
2. Enter feature: `User Login`
3. Select: `5` test cases
4. Click **"Generate Test Cases"**
5. Download Excel or CSV

**Example Output:**
```
Test Case 1: Valid Login Test
Description: Verify user can login with valid credentials
Preconditions: User account exists
Steps: 1. Enter username, 2. Enter password, 3. Click login
Expected: Redirected to dashboard
Test Data: username=testuser, password=Test@123
```

---

### Generate Selenium Script

1. Go to **"Generate Selenium Script"** tab
2. Enter scenario: `Login Test`
3. Enter URL (optional): `https://example.com/login`
4. Click **"Generate Selenium Script"**
5. Download Python script

**Example Output:**
```python
from selenium import webdriver
from selenium.webdriver.common.by import By

def test_login():
    driver = webdriver.Chrome()
    driver.get("https://example.com/login")
    
    driver.find_element(By.ID, "username").send_keys("testuser")
    driver.find_element(By.ID, "password").send_keys("Test@123")
    driver.find_element(By.ID, "loginBtn").click()
    
    assert "Dashboard" in driver.title
    driver.quit()
```

---

### Ask Questions

1. Go to **"Ask Questions"** tab
2. Type: `What is the username field ID?`
3. Click **"Get Answer"**
4. View answer with sources

**Example Answer:**
```
The username field has ID "username", type is text input, 
maximum length is 50 characters, and only accepts alphanumeric characters.

Sources: sample_login_spec.txt, sample_login_page.html
```

---

## 📁 Adding Your Own Documents

### Method 1: Via Web UI

1. Click **"Upload Documents"** in sidebar
2. Select files (HTML, PDF, TXT, DOCX)
3. Click upload
4. Click **"Build/Rebuild Knowledge Base"**

### Method 2: Via File System

```bash
# Copy your files to documents folder
cp /path/to/your/specs.pdf documents/
cp /path/to/your/page.html documents/

# Then rebuild in app (or restart)
```

---

## 🔍 Troubleshooting

### "HUGGINGFACE_TOKEN not set"

**Problem:** `.env` file not found or token missing

**Solution:**
```bash
# Check .env file exists
ls -la .env

# Verify contents
cat .env

# Should show:
# HUGGINGFACE_TOKEN=hf_...
```

---

### "No documents found"

**Problem:** Documents folder is empty

**Solution:**
```bash
# Check documents
ls documents/

# Should show sample files:
# sample_login_spec.txt
# sample_login_page.html
```

---

### Models downloading slowly

**Problem:** First run downloads ~4GB of models

**Solution:** 
- Be patient (only happens once)
- Models are cached in `~/.cache/huggingface/`
- Subsequent runs are instant

---

### Port already in use

**Problem:** Streamlit port 8501 occupied

**Solution:**
```bash
# Use different port
streamlit run app.py --server.port 8502
```

---

## 📊 Expected First Run Timeline

| Step | Time | What's Happening |
|------|------|------------------|
| Install dependencies | 2-3 min | Downloading Python packages |
| First app launch | 1-2 min | Loading libraries |
| Model download | 3-5 min | Downloading embedding model |
| LLM download | 5-10 min | Downloading language model |
| Build KB | 30-60 sec | Processing documents |
| **Total First Time** | **12-20 min** | Only happens once! |
| **Subsequent Runs** | **5-10 sec** | Models are cached |

---

## 🎯 Quick Test Sequence

**Complete test in 2 minutes:**

```bash
# 1. Start app
streamlit run app.py

# 2. Build KB (sidebar button)
# 3. Generate test case for "Login"
# 4. Generate Selenium script for "Login Test"
# 5. Ask: "What are the field IDs?"
```

**You should get:**
- ✅ 5 test cases in Excel format
- ✅ Complete Python Selenium script
- ✅ Answer with field IDs from documents

---

## 💡 Pro Tips

### Tip 1: Keep Documents Organized
```
documents/
├── specifications/
│   ├── login_spec.txt
│   └── checkout_spec.pdf
├── html_pages/
│   ├── login.html
│   └── checkout.html
└── api_docs/
    └── api_reference.md
```

### Tip 2: Use Descriptive Feature Names
❌ Bad: "Test 1"
✅ Good: "User Login with Valid Credentials"

### Tip 3: Rebuild KB After Adding Documents
- Always click "Rebuild" after uploading new files
- Vector database needs to be updated

### Tip 4: Check Sources
- Always review "Sources" in output
- Ensures answers come from your docs
- Helps verify accuracy

---

## 🚀 Next Steps

Once comfortable with basics:

1. **Read full README.md** - Detailed documentation
2. **Check ARCHITECTURE.md** - System design details
3. **Review SETUP_GUIDE.md** - Advanced configuration
4. **Explore source code** - Understand implementation

---

## 📞 Still Need Help?

### Quick Checks:
```bash
# 1. Verify Python version (need 3.8+)
python3 --version

# 2. Check .env file
cat .env

# 3. Test configuration
python3 -c "from config.config import Config; Config.validate()"

# 4. List documents
ls -l documents/

# 5. Check if models cached
ls ~/.cache/huggingface/hub/
```

---

## 🎉 You're Ready!

Your RAG-based QA automation system is now ready to:
- ✅ Generate test cases from specifications
- ✅ Create Selenium scripts from HTML
- ✅ Answer questions about your documents
- ✅ Export results in multiple formats

**Enjoy automating your QA process! 🚀**
