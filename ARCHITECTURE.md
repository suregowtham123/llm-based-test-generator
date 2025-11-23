# 🏗️ System Architecture - RAG QA Automation

## 📊 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE LAYER                         │
├─────────────────────────────────┬───────────────────────────────────┤
│     Streamlit Web UI (app.py)   │   CLI Interface (main.py)         │
│  - File Upload                   │  - Menu-driven interface          │
│  - Interactive Forms             │  - Console output                 │
│  - Result Visualization          │  - File-based interaction         │
└─────────────────────────────────┴───────────────────────────────────┘
                                   ↓
┌─────────────────────────────────────────────────────────────────────┐
│                      APPLICATION LOGIC LAYER                         │
├──────────────────────┬──────────────────────┬──────────────────────┤
│  Document Processor  │  RAG System          │  Generators          │
│  - HTML Parser       │  - Embedding Model   │  - Test Case Gen     │
│  - PDF Parser        │  - Vector Search     │  - Selenium Gen      │
│  - Text Chunking     │  - LLM Integration   │  - Output Format     │
└──────────────────────┴──────────────────────┴──────────────────────┘
                                   ↓
┌─────────────────────────────────────────────────────────────────────┐
│                         DATA STORAGE LAYER                           │
├─────────────────────────────┬───────────────────────────────────────┤
│  FAISS Vector Database      │   File System                         │
│  - Embeddings Storage        │   - Input Documents                   │
│  - Similarity Search Index   │   - Generated Outputs                 │
│  - Metadata Storage          │   - Configuration Files               │
└─────────────────────────────┴───────────────────────────────────────┘
                                   ↓
┌─────────────────────────────────────────────────────────────────────┐
│                       EXTERNAL SERVICES LAYER                        │
├─────────────────────────────────────────────────────────────────────┤
│                    HuggingFace Hub                                   │
│  - Embedding Models (sentence-transformers)                          │
│  - LLM Models (Mistral, etc.)                                        │
│  - Model Downloads & Caching                                         │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 🔄 RAG Pipeline Flow

```
┌──────────────┐
│   Document   │  (HTML, PDF, TXT, DOCX)
└──────┬───────┘
       ↓
┌──────────────────────────┐
│  Document Processor      │
│  - Extract text          │
│  - Clean & normalize     │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│  Text Chunking           │
│  - Split into 500 words  │
│  - 50 word overlap       │
│  - Maintain context      │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│  Embedding Generation    │
│  - Convert to vectors    │
│  - 384 dimensions        │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│  FAISS Vector Database   │
│  - Store embeddings      │
│  - Build search index    │
└──────┬───────────────────┘
       │
       │  [QUERY TIME]
       ↓
┌──────────────────────────┐
│  User Query              │  "Generate test cases for login"
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│  Query Embedding         │
│  - Convert query to vec  │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│  Similarity Search       │
│  - Find top-K chunks     │
│  - Rank by relevance     │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│  Context Assembly        │
│  - Combine relevant docs │
│  - Add metadata          │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│  LLM Generation          │
│  - Prompt + Context      │
│  - Generate response     │
│  - Constrain to context  │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│  Post-Processing         │
│  - Format output         │
│  - Add sources           │
│  - Validate structure    │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│  Output                  │
│  - Test cases (Excel)    │
│  - Selenium scripts (py) │
│  - Q&A responses         │
└──────────────────────────┘
```

---

## 📦 Component Details

### 1. Document Processor (`src/document_processor.py`)

**Purpose:** Load and process multiple document formats

**Functions:**
- `load_all_documents()` - Scan and load files
- `_read_html()` - Parse HTML with BeautifulSoup
- `_read_pdf()` - Extract PDF text
- `_read_text()` - Read plain text files
- `_read_docx()` - Parse Word documents
- `chunk_documents()` - Split into manageable chunks

**Input:** Files in `documents/` folder
**Output:** List of document chunks with metadata

---

### 2. RAG System (`src/rag_system.py`)

**Purpose:** Core retrieval and generation logic

**Components:**
- **Embedding Model:** `sentence-transformers/all-MiniLM-L6-v2`
  - Converts text to 384-dimensional vectors
  - Fast inference time
  - Good balance of speed/accuracy

- **LLM Model:** `mistralai/Mistral-7B-Instruct-v0.1`
  - 7 billion parameter model
  - Instruction-tuned for tasks
  - Efficient inference

- **Vector Database:** FAISS (Facebook AI Similarity Search)
  - In-memory vector storage
  - Fast similarity search (L2 distance)
  - Scalable to millions of vectors

**Functions:**
- `build_vector_db()` - Create searchable index
- `load_vector_db()` - Load existing index
- `retrieve()` - Find relevant documents
- `generate_response()` - Create LLM output
- `rag_query()` - End-to-end RAG pipeline

---

### 3. Test Case Generator (`src/test_case_generator.py`)

**Purpose:** Generate structured test cases from specs

**Process:**
1. Query RAG system with feature name
2. Retrieve relevant specification chunks
3. Generate test cases with LLM
4. Parse and structure output
5. Export to Excel/CSV

**Output Format:**
- Test Case ID
- Description
- Preconditions
- Test Steps
- Expected Result
- Test Data
- Sources (document references)
- Generated Date

---

### 4. Selenium Script Generator (`src/selenium_generator.py`)

**Purpose:** Create Selenium automation scripts from HTML docs

**Process:**
1. Query RAG system with test scenario
2. Retrieve HTML structure and element IDs
3. Generate Python Selenium code
4. Include proper waits and assertions
5. Add error handling

**Output:** Complete Python script with:
- WebDriver setup
- Element locators (from actual HTML)
- Test steps
- Assertions
- Cleanup

---

## 🔐 Security & Configuration

### Configuration (`config/config.py`)

**Environment Variables:**
```python
HUGGINGFACE_TOKEN      # API access token
EMBEDDING_MODEL        # Model identifier
LLM_MODEL             # Model identifier
```

**Settings:**
```python
CHUNK_SIZE = 500      # Words per chunk
CHUNK_OVERLAP = 50    # Overlap for context
TOP_K_RESULTS = 5     # Retrieved documents
```

**Security:**
- Tokens stored in `.env` (not committed)
- Read-only model access
- No sensitive data in logs

---

## 📊 Data Flow Diagram

### Build Phase:
```
Documents → Parser → Chunks → Embeddings → FAISS Index
```

### Query Phase:
```
User Query → Query Embedding → FAISS Search → Top-K Chunks
    ↓
LLM Prompt ← Context Assembly ← Ranked Results
    ↓
Generated Output → Format → Save/Display
```

---

## 🎯 Key Design Decisions

### Why RAG?
- **Accuracy:** Grounds responses in real documents
- **Traceability:** Shows source for each output
- **No Hallucination:** LLM constrained to provided context
- **Updatable:** Add new docs without retraining

### Why FAISS?
- **Fast:** Optimized similarity search
- **Scalable:** Handles large document sets
- **Lightweight:** Runs on CPU
- **Offline:** No external dependencies

### Why Sentence Transformers?
- **Semantic:** Understands meaning, not just keywords
- **Pre-trained:** No training required
- **Efficient:** Fast encoding
- **Quality:** Good retrieval performance

### Why Mistral-7B?
- **Open Source:** Free to use
- **Instruction-tuned:** Follows prompts well
- **Efficient:** Runs on consumer hardware
- **Quality:** Strong performance for size

---

## 🔄 Scalability Considerations

### Current Capacity:
- Documents: Up to 10,000 pages
- Vector DB: Up to 1M embeddings
- Query Time: < 2 seconds
- Memory: ~4-8GB RAM

### Optimization Options:
1. **Use GPU:** Faster embedding/generation
2. **Quantization:** Reduce model size (int8/int4)
3. **Approximate Search:** FAISS IVF for larger sets
4. **Caching:** Store frequent queries
5. **Batch Processing:** Handle multiple queries

---

## 🧪 Testing Strategy

### Unit Tests:
- Document parsing accuracy
- Chunking consistency
- Embedding generation
- Vector search correctness

### Integration Tests:
- End-to-end RAG pipeline
- File I/O operations
- Model inference
- Output formatting

### Quality Checks:
- Test case completeness
- Selenium script validity
- Source attribution accuracy
- Response relevance

---

## 📈 Future Enhancements

### Potential Improvements:
1. **Multi-language Support:** Non-English documents
2. **Advanced Chunking:** Semantic splitting
3. **Query Expansion:** Better retrieval
4. **Fine-tuning:** Domain-specific models
5. **API Interface:** REST API for integration
6. **Version Control:** Track document changes
7. **Collaborative:** Multi-user support
8. **Analytics:** Usage statistics

---

## 📚 Technology Stack Summary

| Layer | Technology | Purpose |
|-------|-----------|---------|
| UI | Streamlit | Web interface |
| Backend | Python 3.8+ | Core logic |
| Document Processing | BeautifulSoup, PyPDF2, python-docx | File parsing |
| Embeddings | Sentence Transformers | Text vectorization |
| Vector DB | FAISS | Similarity search |
| LLM | HuggingFace Transformers | Text generation |
| Data Export | Pandas, openpyxl | Excel/CSV output |
| Browser Automation | Selenium | Script generation |
| Configuration | python-dotenv | Environment management |

---

## 🎓 For Academic Reports

### Architecture Type:
**Microservice-inspired layered architecture with RAG pattern**

### Key Patterns:
1. **Repository Pattern:** Document storage abstraction
2. **Strategy Pattern:** Multiple file parsers
3. **Pipeline Pattern:** RAG processing flow
4. **Factory Pattern:** Generator instantiation

### Design Principles:
- **Separation of Concerns:** Each module has single responsibility
- **Modularity:** Easy to extend/replace components
- **Loose Coupling:** Minimal dependencies between layers
- **High Cohesion:** Related functionality grouped together

### Quality Attributes:
- **Maintainability:** Clear structure, documented code
- **Testability:** Isolated components, mockable dependencies
- **Scalability:** Can handle growing document sets
- **Reliability:** Error handling throughout
- **Usability:** Simple interfaces (UI + CLI)

---

This architecture ensures the system is **robust, maintainable, and production-ready** while being simple enough for academic demonstration.
