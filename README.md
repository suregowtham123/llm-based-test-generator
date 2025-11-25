# RAG-based QA Automation System

A Retrieval-Augmented Generation system for generating test cases and Selenium automation scripts from project documentation.

## Overview

This system uses RAG to ensure generated outputs are grounded in actual documentation rather than hallucinated content. It processes your project documents (HTML, PDF, TXT, DOCX), stores them as vector embeddings in a FAISS database, and uses retrieved context to generate accurate test cases and Selenium scripts.

### Core Functionality

1. **Document Ingestion** - Processes various file formats, chunks text, generates embeddings, and stores in FAISS
2. **Contextual Retrieval** - Converts queries to embeddings and retrieves relevant document chunks
3. **Grounded Generation** - Uses retrieved context to generate test cases and Selenium scripts based on real specifications

## Architecture

```
User (Streamlit/CLI)
        |
        v
Document Processor (HTML/PDF/TXT/DOCX)
        |
        +---> Embedding Model (sentence-transformers/all-MiniLM-L6-v2)
        |
        +---> Text Chunking (500 words, 50 word overlap)
        |
        v
Vector Database (FAISS)
        |
        v
RAG Retrieval --> LLM (Mistral-7B-Instruct)
                        |
        +---------------+---------------+
        |               |               |
        v               v               v
   Test Cases    Selenium Scripts    Q&A
```

## Requirements

- Python 3.8+
- HuggingFace account and API token

## Setup

### 1. Install dependencies

```bash
# Using virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure HuggingFace token

Get your token from https://huggingface.co/settings/tokens (Read access is sufficient).

Create `.env` in the project root:

```env
HUGGINGFACE_TOKEN=hf_your_token_here
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
LLM_MODEL=mistralai/Mistral-7B-Instruct-v0.1
```

### 3. Add documents

Place your project documentation in the `documents/` folder. Supported formats: `.html`, `.htm`, `.txt`, `.pdf`, `.docx`, `.md`

## Usage

### Streamlit UI

```bash
streamlit run app.py
```

Access at `http://localhost:8501`

### CLI

```bash
python main.py
```

## Project Structure

```
qa/
├── config/config.py           # Configuration
├── src/
│   ├── document_processor.py  # Document loading and chunking
│   ├── rag_system.py          # RAG implementation with FAISS
│   ├── test_case_generator.py # Test case generation
│   └── selenium_generator.py  # Selenium script generation
├── documents/                 # Input documents
├── output/                    # Generated outputs
├── vector_db/                 # FAISS index
├── main.py                    # CLI entry point
├── app.py                     # Streamlit UI
└── requirements.txt           # Dependencies
```

## Technical Details

### RAG Pipeline

The system follows a standard RAG architecture:

1. Documents are chunked into 500-word segments with 50-word overlap
2. Each chunk is embedded using `sentence-transformers/all-MiniLM-L6-v2` (384-dim vectors)
3. Embeddings are indexed in FAISS for fast similarity search
4. Queries are embedded and matched against the index to retrieve top-k relevant chunks
5. Retrieved context is passed to Mistral-7B-Instruct for generation

### Output Formats

**Test Cases**: Excel/CSV with test case ID, description, preconditions, steps, expected results, test data, and source references.

**Selenium Scripts**: Python scripts with element locators extracted from HTML, wait conditions, and assertions.

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `HUGGINGFACE_TOKEN not set` | Verify `.env` exists and token is correct (starts with `hf_`) |
| `No documents found` | Add supported file formats to `documents/` folder |
| Model download fails | Check internet connection and token permissions |
| Memory issues | Use `faiss-cpu`, reduce chunk size, or use a smaller model |

## License

Educational use.
