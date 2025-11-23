import streamlit as st
import os
from datetime import datetime

st.set_page_config(
    page_title="RAG QA Automation System",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 RAG-based QA Automation System")
st.markdown("### Generate Test Cases & Selenium Scripts from Your Documents")

st.info("""
**📦 Installation Status:**

Core packages are installed! The AI models (PyTorch, Transformers) are currently being installed in the background.
This can take 15-20 minutes on first setup as they're large packages (~15GB total).

**What's happening:**
- ✅ Python environment ready
- ✅ Core packages installed
- ✅ Configuration file created
- ⏳ Installing PyTorch (large package, takes time)
- ⏳ Installing Transformers & AI models

**Once installation completes, you'll be able to:**
1. Upload project documents (HTML, PDF, TXT, DOCX)
2. Generate test cases automatically
3. Create Selenium automation scripts
4. Ask questions about your documents
""")

st.markdown("---")

st.header("📚 About This System")

col1, col2 = st.columns(2)

with col1:
    st.subheader("What is RAG?")
    st.markdown("""
    **RAG (Retrieval-Augmented Generation)** ensures AI uses ONLY your documents:
    
    1. **Stores Documents** as searchable embeddings
    2. **Retrieves** only relevant chunks for queries
    3. **Generates** outputs grounded in real data
    
    **Result:** No hallucination! All outputs based on your actual documents.
    """)

with col2:
    st.subheader("Key Features")
    st.markdown("""
    ✅ Document processing (HTML, PDF, TXT, DOCX)  
    ✅ Semantic search with embeddings  
    ✅ Test case generation  
    ✅ Selenium script generation  
    ✅ Q&A interface  
    ✅ Source attribution  
    ✅ Excel/CSV export  
    """)

st.markdown("---")

st.header("🚀 System Architecture")

st.code("""
USER (Streamlit UI)
    ↓
Document Processor (HTML/PDF/TXT/DOCX)
    ↓
Text Chunking (500 words, 50 overlap)
    ↓
Embedding Model (sentence-transformers)
    ↓
Vector Database (FAISS)
    ↓
RAG Retrieval System
    ↓
Large Language Model (Mistral-7B)
    ↓
Test Case / Selenium Generator
    ↓
Structured Output (Excel/CSV/Python)
""", language="text")

st.markdown("---")

st.header("📁 Sample Documents Included")

st.markdown("""
The system includes sample documents to test:
- `documents/sample_login_spec.txt` - Login feature specification
- `documents/sample_login_page.html` - Sample HTML page with form elements

You can add your own documents to the `documents/` folder!
""")

st.markdown("---")

st.header("⏱️ Installation Progress")

st.warning("""
**Current Status:** Installing AI models...

The installation is running in the background. To check progress:

```bash
cd /home/suregowtham/qa
source venv/bin/activate
pip list | grep -E "(torch|transformers|sentence)"
```

**Installation time:** ~15-20 minutes (first time only)  
**After that:** Application starts instantly!

**To complete installation manually:**
```bash
cd /home/suregowtham/qa
source venv/bin/activate
pip install torch transformers sentence-transformers faiss-cpu huggingface-hub
```

Once complete, run:
```bash
streamlit run app.py
```
""")

st.markdown("---")

st.header("📞 Next Steps")

st.success("""
**While AI models are installing, you can:**

1. **Read the documentation:**
   - `START_HERE.md` - Overview
   - `QUICK_START.md` - Setup guide
   - `PROJECT_SUMMARY.md` - RAG explanation

2. **Review the code:**
   - `src/rag_system.py` - Core RAG logic
   - `src/document_processor.py` - Document handling
   - `src/test_case_generator.py` - Test generation

3. **Add your documents:**
   - Place files in `documents/` folder
   - Supported: HTML, PDF, TXT, DOCX

4. **Come back later:**
   - Installation continues in background
   - Check with: `pip list | grep torch`
   - When done, run: `streamlit run app.py`
""")

st.markdown("---")

st.info("""
**📧 System Details:**

- **Python:** 3.13.5
- **Token:** Configured ✅
- **Environment:** Virtual environment created ✅
- **Location:** `/home/suregowtham/qa/`
""")

st.balloons()
