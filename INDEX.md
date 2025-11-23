# 📚 Project Index - RAG QA Automation System

## 🗂️ Complete File Reference

### 📖 Documentation Files

| File | Purpose | When to Read |
|------|---------|--------------|
| **README.md** | Main documentation, complete guide | Start here first |
| **QUICK_START.md** | 5-minute setup guide | Want to start immediately |
| **SETUP_GUIDE.md** | Detailed setup with HuggingFace token | Need step-by-step instructions |
| **ARCHITECTURE.md** | System design and technical details | For reports/understanding design |
| **PROJECT_SUMMARY.md** | Overview and academic explanation | For presentations/reports |
| **INDEX.md** | This file - complete reference | Finding specific information |

---

### 💻 Source Code Files

| File | Lines | Description |
|------|-------|-------------|
| **config/config.py** | ~30 | Configuration settings and validation |
| **src/document_processor.py** | ~95 | Load and chunk documents (HTML/PDF/TXT/DOCX) |
| **src/rag_system.py** | ~120 | Core RAG implementation with FAISS and LLM |
| **src/test_case_generator.py** | ~85 | Generate test cases from specifications |
| **src/selenium_generator.py** | ~70 | Generate Selenium automation scripts |
| **main.py** | ~180 | Command-line interface application |
| **app.py** | ~280 | Streamlit web UI application |

**Total Code:** ~860 lines

---

### 📄 Configuration Files

| File | Purpose |
|------|---------|
| **requirements.txt** | Python dependencies (17 packages) |
| **.env.example** | Environment variable template |
| **.env** | Your credentials (create this, not in git) |
| **.gitignore** | Files to exclude from version control |

---

### 📁 Sample Data Files

| File | Type | Purpose |
|------|------|---------|
| **documents/sample_login_spec.txt** | Text | Sample login feature specification |
| **documents/sample_login_page.html** | HTML | Sample login page with form elements |

---

## 🎯 Quick Navigation Guide

### "I want to..."

#### 🚀 Get Started Quickly
→ Read: **QUICK_START.md** (5 minutes)  
→ Then run: `streamlit run app.py`

#### 📝 Understand the System
→ Read: **PROJECT_SUMMARY.md** (RAG explanation)  
→ Then: **ARCHITECTURE.md** (technical details)

#### 🔧 Setup from Scratch
→ Read: **SETUP_GUIDE.md** (token instructions)  
→ Create: `.env` file  
→ Run: `pip install -r requirements.txt`

#### 📚 Write a Report
→ Read: **PROJECT_SUMMARY.md** (academic explanation)  
→ Read: **ARCHITECTURE.md** (system design)  
→ Use: Diagrams and explanations provided

#### 💡 Understand the Code
→ Start: **src/rag_system.py** (core logic)  
→ Then: **src/document_processor.py** (input)  
→ Then: **src/test_case_generator.py** (output)

#### 🐛 Troubleshoot Issues
→ Read: **README.md** (Troubleshooting section)  
→ Read: **SETUP_GUIDE.md** (Common problems)  
→ Verify: `.env` file exists and is correct

---

## 📊 Code Organization

### Module Dependencies

```
app.py (UI)
    ↓ imports
config/config.py
    ↓
src/document_processor.py
    ↓
src/rag_system.py
    ↓
src/test_case_generator.py
src/selenium_generator.py
```

### Data Flow

```
documents/          →  Document Processor  →  RAG System
(Input files)          (Parse & Chunk)        (Embed & Index)
                                                    ↓
                                              Vector Database
                                                    ↓
User Query  →  RAG Retrieval  →  LLM Generation  →  Output
(Streamlit)    (Search DB)       (Create text)      (Excel/Python)
```

---

## 🔍 Feature Location Guide

### "Where is the code for..."

| Feature | File | Function/Section |
|---------|------|------------------|
| Reading HTML files | `src/document_processor.py` | `_read_html()` |
| Reading PDF files | `src/document_processor.py` | `_read_pdf()` |
| Text chunking | `src/document_processor.py` | `chunk_documents()` |
| Embedding generation | `src/rag_system.py` | `__init__()` (model loading) |
| Vector database | `src/rag_system.py` | `build_vector_db()` |
| Similarity search | `src/rag_system.py` | `retrieve()` |
| LLM inference | `src/rag_system.py` | `generate_response()` |
| Test case generation | `src/test_case_generator.py` | `generate_test_cases()` |
| Selenium generation | `src/selenium_generator.py` | `generate_selenium_script()` |
| Web UI | `app.py` | `main()` |
| CLI menu | `main.py` | `main_menu()` |
| Configuration | `config/config.py` | `Config` class |

---

## 📖 Documentation Reading Order

### For Students (First Time)
1. **QUICK_START.md** - Get it running
2. **PROJECT_SUMMARY.md** - Understand RAG
3. **README.md** - Full details
4. **ARCHITECTURE.md** - System design
5. Source code - Implementation

### For Developers
1. **README.md** - Overview and setup
2. **ARCHITECTURE.md** - System design
3. **src/rag_system.py** - Core implementation
4. Other source files - Features
5. **app.py** - UI implementation

### For Report Writing
1. **PROJECT_SUMMARY.md** - Explanations
2. **ARCHITECTURE.md** - Diagrams and design
3. **README.md** - Features and tech stack
4. Sample outputs - Examples

### For Troubleshooting
1. **README.md** - Troubleshooting section
2. **SETUP_GUIDE.md** - Setup verification
3. `.env.example` - Configuration reference
4. Check files exist in correct locations

---

## 🎓 Academic Reference Guide

### For Introduction Section
- **PROJECT_SUMMARY.md** → "Project Overview"
- **README.md** → "What This Project Does"

### For Literature Review
- **PROJECT_SUMMARY.md** → "What is RAG and Why Use It?"
- **ARCHITECTURE.md** → "Key Design Decisions"

### For Methodology
- **ARCHITECTURE.md** → "RAG Pipeline Flow"
- **PROJECT_SUMMARY.md** → "How RAG Works (Detailed)"

### For Implementation
- **ARCHITECTURE.md** → "Component Details"
- Source code files with comments

### For Results
- Sample outputs in `output/` folder
- Screenshots of generated test cases
- Example Selenium scripts

### For System Design
- **ARCHITECTURE.md** → Architecture diagrams
- **PROJECT_SUMMARY.md** → "System Architecture"

### For Technology Stack
- **PROJECT_SUMMARY.md** → "Technology Stack"
- **requirements.txt** → Dependencies

---

## 🔧 Configuration Reference

### Environment Variables

| Variable | Example | Required | Purpose |
|----------|---------|----------|---------|
| `HUGGINGFACE_TOKEN` | `hf_abc...` | ✅ Yes | API access for models |
| `EMBEDDING_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | ❌ No | Embedding model ID |
| `LLM_MODEL` | `mistralai/Mistral-7B-Instruct-v0.1` | ❌ No | Language model ID |

**Location:** `.env` file in project root  
**Template:** `.env.example`

### System Settings

| Setting | Default | Purpose |
|---------|---------|---------|
| `CHUNK_SIZE` | 500 | Words per document chunk |
| `CHUNK_OVERLAP` | 50 | Words overlapping between chunks |
| `TOP_K_RESULTS` | 5 | Number of retrieved documents |
| `DOCUMENTS_DIR` | `documents` | Input folder |
| `OUTPUT_DIR` | `output` | Output folder |
| `VECTOR_DB_PATH` | `vector_db` | Vector database folder |

**Location:** `config/config.py`

---

## 📁 Directory Structure

```
qa/
│
├── 📚 Documentation (6 files)
│   ├── README.md              - Main documentation
│   ├── QUICK_START.md         - 5-minute setup
│   ├── SETUP_GUIDE.md         - Detailed setup
│   ├── ARCHITECTURE.md        - System design
│   ├── PROJECT_SUMMARY.md     - Overview
│   └── INDEX.md               - This file
│
├── 💻 Source Code (7 files, ~860 lines)
│   ├── config/
│   │   └── config.py          - Configuration
│   ├── src/
│   │   ├── document_processor.py
│   │   ├── rag_system.py
│   │   ├── test_case_generator.py
│   │   └── selenium_generator.py
│   ├── main.py                - CLI application
│   └── app.py                 - Web UI application
│
├── ⚙️ Configuration (4 files)
│   ├── requirements.txt       - Dependencies
│   ├── .env.example           - Config template
│   ├── .env                   - Your credentials
│   └── .gitignore             - Git exclusions
│
├── 📁 Data Folders
│   ├── documents/             - Input documents
│   │   ├── sample_login_spec.txt
│   │   └── sample_login_page.html
│   ├── output/                - Generated files
│   └── vector_db/             - FAISS index
│
└── 📦 Dependencies
    └── requirements.txt       - 17 Python packages
```

---

## 🚀 Command Reference

### Setup Commands

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Verify setup
python3 -c "from config.config import Config; Config.validate()"
```

### Run Commands

```bash
# Run web UI (recommended)
streamlit run app.py

# Run CLI
python main.py

# Run with custom port
streamlit run app.py --server.port 8502
```

### Utility Commands

```bash
# List documents
ls -l documents/

# Check configuration
cat .env

# View outputs
ls -l output/

# Check vector database
ls -l vector_db/
```

---

## 📊 Statistics

### Project Size
- **Python Files:** 7 files
- **Documentation:** 6 markdown files
- **Total Code:** ~860 lines
- **Dependencies:** 17 packages
- **Sample Documents:** 2 files

### Model Sizes
- **Embedding Model:** ~90 MB
- **LLM Model:** ~15 GB
- **Total Download:** ~15 GB (first time only)

### Performance
- **Setup Time:** ~15-20 minutes (first time)
- **Subsequent Runs:** 5-10 seconds
- **Query Response:** 2-5 seconds
- **Document Processing:** ~1 second per file

---

## 🎯 Key Concepts Explained

### Where to Learn About...

| Concept | File | Section |
|---------|------|---------|
| **What is RAG?** | PROJECT_SUMMARY.md | "What is RAG and Why Use It?" |
| **How RAG works** | PROJECT_SUMMARY.md | "How RAG Works (Detailed)" |
| **Why use embeddings** | ARCHITECTURE.md | "Why Sentence Transformers?" |
| **Vector database** | ARCHITECTURE.md | "Why FAISS?" |
| **Test case generation** | ARCHITECTURE.md | "Test Case Generator" |
| **Selenium scripts** | ARCHITECTURE.md | "Selenium Script Generator" |
| **System architecture** | ARCHITECTURE.md | "High-Level Architecture" |
| **Technology choices** | ARCHITECTURE.md | "Key Design Decisions" |

---

## 📞 Support Resources

### Documentation
- All `.md` files in project root
- Code comments in source files
- Sample documents in `documents/`

### External Links
- HuggingFace Token: https://huggingface.co/settings/tokens
- Streamlit Docs: https://docs.streamlit.io/
- FAISS Guide: https://github.com/facebookresearch/faiss
- Selenium Docs: https://www.selenium.dev/documentation/

### Troubleshooting
1. Check **README.md** → Troubleshooting section
2. Check **SETUP_GUIDE.md** → Troubleshooting section
3. Verify `.env` file exists and is correct
4. Ensure all dependencies installed
5. Check Python version (need 3.8+)

---

## ✅ Completion Checklist

Use this to verify your project is complete:

### Setup
- [ ] `.env` file created with HuggingFace token
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Configuration validated (no errors)
- [ ] Sample documents present in `documents/`

### Functionality
- [ ] App starts without errors (`streamlit run app.py`)
- [ ] Can build knowledge base
- [ ] Can generate test cases
- [ ] Can generate Selenium scripts
- [ ] Can ask questions
- [ ] Can download outputs

### Documentation
- [ ] Read README.md
- [ ] Read QUICK_START.md
- [ ] Understand PROJECT_SUMMARY.md
- [ ] Review ARCHITECTURE.md (for reports)

### For Submission
- [ ] All source files present
- [ ] Documentation complete
- [ ] Sample outputs generated
- [ ] Screenshots taken
- [ ] `.env` file excluded (use `.gitignore`)

---

## 🎉 You're All Set!

You now have:
- ✅ Complete RAG-based QA automation system
- ✅ Full documentation (6 guides)
- ✅ Clean, commented source code
- ✅ Sample documents to test
- ✅ Multiple interfaces (Web + CLI)
- ✅ Production-ready architecture

**Perfect for assignments, reports, and real-world use! 🚀**

---

## 📝 Quick Reference Card

```
┌─────────────────────────────────────────────────────┐
│         RAG QA AUTOMATION - QUICK REFERENCE          │
├─────────────────────────────────────────────────────┤
│ Setup:   QUICK_START.md                             │
│ Usage:   README.md                                   │
│ Report:  PROJECT_SUMMARY.md + ARCHITECTURE.md       │
│ Issues:  Troubleshooting sections in docs           │
│                                                       │
│ Run Web: streamlit run app.py                       │
│ Run CLI: python main.py                             │
│                                                       │
│ Token:   https://huggingface.co/settings/tokens     │
│ Config:  .env file in project root                  │
│                                                       │
│ Input:   documents/ folder                          │
│ Output:  output/ folder                             │
└─────────────────────────────────────────────────────┘
```

**Happy Automating! 🤖✨**
