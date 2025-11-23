# 🤖 RAG-based QA Automation System

A complete **Retrieval-Augmented Generation (RAG)** system that generates test cases and Selenium automation scripts from your project documentation.

## 🎯 What This Project Does

**RAG ensures the system uses ONLY information from uploaded documents and does NOT hallucinate.**

### Three Main Functions:

1. **📚 Stores Documents as Searchable Knowledge**
   - Reads HTML, PDF, TXT, DOCX files
   - Splits into chunks
   - Converts to embeddings
   - Stores in FAISS vector database

2. **🔍 Retrieves Only Relevant Information**
   - Converts user query to embedding
   - Searches vector database
   - Finds related chunks
   - Sends to LLM with context

3. **✅ Ensures Grounded Outputs**
   - Test cases based on real specs
   - Selenium scripts match real HTML
   - No made-up requirements

---

## 🏗️ System Architecture

```
               ┌────────────────────────┐
               │   USER (Streamlit UI)   │
               └───────────┬────────────┘
                           │
                           ▼
               ┌────────────────────────┐
               │   Document Processor   │
               │   (HTML/PDF/TXT/DOCX)  │
               └───────────┬────────────┘
                           │
           ┌───────────────┼────────────────┐
           │               │                │
           ▼               ▼                ▼
┌────────────────┐  ┌────────────────┐  ┌────────────────┐
│ Embedding Model│  │ Text Chunking  │  │ Vector Database│
│ (HuggingFace)  │  │                │  │     (FAISS)    │
└────────────────┘  └────────────────┘  └────────┬───────┘
                                                  │
                                                  ▼
                                       ┌────────────────────┐
                                       │  RAG Retrieval     │
                                       │  System            │
                                       └──────────┬─────────┘
                                                  │
                                                  ▼
                                       ┌────────────────────┐
                                       │ Large Language     │
                                       │ Model (HuggingFace)│
                                       └──────────┬─────────┘
                                                  │
                             ┌────────────────────┼───────────────────┐
                             │                    │                   │
                             ▼                    ▼                   ▼
                  ┌─────────────────┐  ┌──────────────────┐  ┌────────────────┐
                  │ Test Case        │  │ Selenium Script   │  │ Q&A Interface  │
                  │ Generator        │  │ Generator         │  │                │
                  └─────────────────┘  └──────────────────┘  └────────────────┘
```

---

## 📋 Prerequisites

- Python 3.8+
- HuggingFace Account & Token

---

## 🔧 Installation & Setup

### Step 1: Clone/Download Project

```bash
cd /home/suregowtham/qa
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

Or using virtual environment (recommended):

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Step 3: Get HuggingFace Token

**Follow these steps carefully:**

1. Go to [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
2. Click **"New token"**
3. Give it a name (e.g., `qa-automation`)
4. Select **"Read"** access
5. Click **"Generate token"**
6. **COPY the token** (starts with `hf_...`)

### Step 4: Create Configuration File

Create a file named `.env` in the project root:

```bash
touch .env
```

Add your HuggingFace token to `.env`:

```env
HUGGINGFACE_TOKEN=hf_your_actual_token_here
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
LLM_MODEL=mistralai/Mistral-7B-Instruct-v0.1
```

**Example:**
```env
HUGGINGFACE_TOKEN=hf_AbCdEfGhIjKlMnOpQrStUvWxYz1234567890
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
LLM_MODEL=mistralai/Mistral-7B-Instruct-v0.1
```

### Step 5: Add Your Documents

Place your project documents in the `documents/` folder:

```bash
documents/
├── login_page.html
├── specifications.pdf
├── api_docs.txt
└── requirements.docx
```

Supported formats: `.html`, `.htm`, `.txt`, `.pdf`, `.docx`, `.md`

---

## 🚀 Usage

### Option 1: Streamlit UI (Recommended)

```bash
streamlit run app.py
```

Then open your browser to `http://localhost:8501`

**Features:**
- Upload documents via UI
- Generate test cases
- Generate Selenium scripts
- Ask questions about documents
- Download outputs

### Option 2: Command Line Interface

```bash
python main.py
```

**Menu Options:**
1. Generate Test Cases
2. Generate Selenium Script
3. Ask Question about Documents
4. Rebuild Vector Database
5. Exit

---

## 📖 How to Use

### 1. Build Knowledge Base

**First time setup:**
- Add documents to `documents/` folder
- Run application
- Click "Build/Rebuild Knowledge Base" (Streamlit) or it auto-builds (CLI)

### 2. Generate Test Cases

**Streamlit:**
1. Go to "Generate Test Cases" tab
2. Enter feature name (e.g., "User Login")
3. Select number of test cases
4. Click "Generate Test Cases"
5. Download Excel or CSV

**CLI:**
1. Select option 1
2. Enter feature name
3. Enter number of test cases
4. Files saved to `output/` folder

**Output includes:**
- Test Case ID
- Description
- Preconditions
- Test Steps
- Expected Results
- Test Data
- Sources from documents

### 3. Generate Selenium Script

**Streamlit:**
1. Go to "Generate Selenium Script" tab
2. Enter test scenario (e.g., "Login Test")
3. Enter URL (optional)
4. Click "Generate Selenium Script"
5. Download Python script

**CLI:**
1. Select option 2
2. Enter test scenario
3. Enter URL (optional)
4. Script saved to `output/` folder

**Output includes:**
- Complete Python Selenium script
- Element locators from HTML
- Wait conditions
- Assertions
- Error handling

### 4. Ask Questions

Query your documents using natural language:

**Example questions:**
- "What are the validation rules for discount codes?"
- "List all input fields on the login page"
- "What API endpoints are documented?"

---

## 📁 Project Structure

```
qa/
├── config/
│   └── config.py              # Configuration settings
├── src/
│   ├── document_processor.py  # Document loading & chunking
│   ├── rag_system.py          # RAG implementation with FAISS
│   ├── test_case_generator.py # Test case generation
│   └── selenium_generator.py  # Selenium script generation
├── documents/                 # Place your documents here
├── output/                    # Generated files saved here
├── vector_db/                 # FAISS index (auto-created)
├── main.py                    # CLI application
├── app.py                     # Streamlit UI application
├── requirements.txt           # Python dependencies
├── .env.example              # Environment template
└── README.md                 # This file
```

---

## 🔬 Technical Details

### RAG Pipeline

1. **Document Loading**
   - Supports multiple formats
   - Extracts text content
   - Preserves source information

2. **Chunking**
   - Splits documents into 500-word chunks
   - 50-word overlap for context
   - Maintains source tracking

3. **Embedding**
   - Uses Sentence Transformers
   - Converts text to dense vectors
   - Enables semantic search

4. **Vector Database**
   - FAISS for fast similarity search
   - Stores embeddings and metadata
   - Supports incremental updates

5. **Retrieval**
   - Converts query to embedding
   - Finds top-k similar chunks
   - Ranks by relevance

6. **Generation**
   - Sends retrieved context to LLM
   - Constrains output to context
   - Prevents hallucination

### Models Used

**Embedding Model:**
- `sentence-transformers/all-MiniLM-L6-v2`
- 384-dimensional embeddings
- Fast and accurate

**LLM Model:**
- `mistralai/Mistral-7B-Instruct-v0.1`
- 7B parameters
- Instruction-tuned

---

## 🎓 For Academic Reports

### One-Line Definition

> **This RAG system stores project documents as searchable embeddings, retrieves only relevant chunks for each query, and ensures all test cases and scripts are generated based on real documentation data.**

### Key Benefits

1. **No Hallucination:** Only uses information from documents
2. **Traceable:** Shows source documents for each output
3. **Accurate:** Based on actual specs and HTML
4. **Scalable:** Handles multiple documents efficiently
5. **Flexible:** Works with various file formats

### Use Cases

- Automated test case generation from requirements
- Selenium script creation from UI documentation
- QA knowledge base querying
- Regression test maintenance
- Documentation-driven testing

---

## 🛠️ Troubleshooting

### Token Error

**Error:** `HUGGINGFACE_TOKEN not set`

**Solution:**
1. Check `.env` file exists
2. Verify token is correct (starts with `hf_`)
3. No spaces around `=` in `.env`

### No Documents Found

**Error:** `No documents found in 'documents/' folder`

**Solution:**
1. Add files to `documents/` folder
2. Check file formats are supported
3. Rebuild knowledge base

### Model Loading Issues

**Error:** `Model download failed`

**Solution:**
1. Check internet connection
2. Verify HuggingFace token has Read access
3. Try a smaller model first

### Memory Issues

**Error:** `CUDA out of memory` or system slowdown

**Solution:**
1. Use CPU-only version (`faiss-cpu`)
2. Reduce chunk size in `config/config.py`
3. Use smaller LLM model

---

## 📞 Support

For issues or questions:
1. Check troubleshooting section
2. Review `.env.example` for correct format
3. Verify all dependencies installed

---

## 📄 License

This project is for educational purposes.

---

## 🎯 Summary

This RAG-based QA automation system:
- ✅ Processes multiple document types
- ✅ Creates searchable knowledge base
- ✅ Generates test cases from specs
- ✅ Creates Selenium scripts from HTML
- ✅ Prevents AI hallucination
- ✅ Provides source traceability
- ✅ Includes web UI and CLI

**Perfect for assignments demonstrating RAG, NLP, and test automation!**
