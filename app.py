import streamlit as st
import os
import sys
from datetime import datetime
import pandas as pd

from config.config import Config
from src.document_processor import DocumentProcessor
from src.rag_system import RAGSystem
from src.test_case_generator import TestCaseGenerator
from src.selenium_generator import SeleniumScriptGenerator

st.set_page_config(
    page_title="RAG QA Automation System",
    page_icon="🤖",
    layout="wide"
)

@st.cache_resource
def initialize_system():
    try:
        Config.validate()
        
        os.makedirs(Config.DOCUMENTS_DIR, exist_ok=True)
        os.makedirs(Config.OUTPUT_DIR, exist_ok=True)
        
        doc_processor = DocumentProcessor(Config.DOCUMENTS_DIR)
        rag_system = RAGSystem(
            Config.EMBEDDING_MODEL,
            Config.LLM_MODEL,
            Config.HUGGINGFACE_TOKEN
        )
        
        # Automatically load existing vector database on startup
        if os.path.exists("vector_db/faiss.index") and os.path.exists("vector_db/chunks.pkl"):
            try:
                rag_system.load_vector_db()
                print("✓ Auto-loaded existing vector database on startup")
            except Exception as e:
                print(f"⚠ Could not auto-load vector DB: {e}")
        
        return doc_processor, rag_system, None
    except ValueError as e:
        return None, None, str(e)

def load_documents(doc_processor, rag_system):
    if rag_system.load_vector_db():
        return True, "Loaded existing vector database"
    
    documents = doc_processor.load_all_documents()
    
    if not documents:
        return False, "No documents found in 'documents/' folder"
    
    chunks = doc_processor.chunk_documents(
        documents,
        chunk_size=Config.CHUNK_SIZE,
        overlap=Config.CHUNK_OVERLAP
    )
    
    rag_system.build_vector_db(chunks)
    
    return True, f"Processed {len(documents)} documents into {len(chunks)} chunks"

def main():
    st.title("🤖 RAG-based QA Automation System")
    st.markdown("### Generate Test Cases & Selenium Scripts from Your Documents")
    
    doc_processor, rag_system, error = initialize_system()
    
    if error:
        st.error(f"❌ Configuration Error: {error}")
        return
    
    st.sidebar.header("📂 Document Management")
    
    # Show vector database status
    if rag_system.vector_db is not None and len(rag_system.chunks) > 0:
        st.sidebar.success(f"✅ Knowledge Base Ready ({len(rag_system.chunks)} chunks)")
    else:
        st.sidebar.warning("⚠️ Knowledge Base Not Loaded")
    
    if st.sidebar.button("🔄 Build/Rebuild Knowledge Base"):
        with st.spinner("Processing documents..."):
            success, message = load_documents(doc_processor, rag_system)
            if success:
                st.sidebar.success(f"✅ {message}")
                st.rerun()  # Refresh to show updated status
            else:
                st.sidebar.error(f"❌ {message}")
    
    uploaded_files = st.sidebar.file_uploader(
        "Upload Documents",
        type=['html', 'htm', 'txt', 'pdf', 'docx', 'md'],
        accept_multiple_files=True
    )
    
    if uploaded_files:
        for uploaded_file in uploaded_files:
            file_path = os.path.join(Config.DOCUMENTS_DIR, uploaded_file.name)
            with open(file_path, 'wb') as f:
                f.write(uploaded_file.getbuffer())
        st.sidebar.success(f"✅ Uploaded {len(uploaded_files)} file(s)")
        st.sidebar.info("⚠️ Click 'Build/Rebuild Knowledge Base' to process")
    
    st.sidebar.markdown("---")
    st.sidebar.info("📁 Place documents in `documents/` folder and rebuild KB")
    
    tabs = st.tabs(["🧪 Generate Test Cases", "🔧 Generate Selenium Script", "❓ Ask Questions", "📊 System Info"])
    
    with tabs[0]:
        st.header("🧪 Test Case Generator")
        st.markdown("Generate test cases based on your project documents using RAG")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            feature = st.text_input(
                "Feature Name",
                placeholder="e.g., User Login, Discount Code, Shopping Cart"
            )
        
        with col2:
            num_cases = st.number_input(
                "Number of Test Cases",
                min_value=1,
                max_value=20,
                value=5
            )
        
        if st.button("Generate Test Cases", type="primary", use_container_width=True):
            if not feature:
                st.error("❌ Please enter a feature name")
            else:
                with st.spinner(f"Generating {num_cases} test cases for '{feature}'..."):
                    try:
                        test_gen = TestCaseGenerator(rag_system)
                        test_cases = test_gen.generate_test_cases(feature, num_cases)
                        
                        st.success(f"✅ Generated {len(test_cases)} test cases")
                        
                        df = pd.DataFrame(test_cases)
                        st.dataframe(df, use_container_width=True)
                        
                        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                        excel_file = f"output/test_cases_{feature.replace(' ', '_')}_{timestamp}.xlsx"
                        csv_file = f"output/test_cases_{feature.replace(' ', '_')}_{timestamp}.csv"
                        
                        test_gen.save_to_excel(test_cases, excel_file)
                        test_gen.save_to_csv(test_cases, csv_file)
                        
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            with open(excel_file, 'rb') as f:
                                st.download_button(
                                    "📥 Download Excel",
                                    f,
                                    file_name=os.path.basename(excel_file),
                                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                                )
                        
                        with col2:
                            with open(csv_file, 'rb') as f:
                                st.download_button(
                                    "📥 Download CSV",
                                    f,
                                    file_name=os.path.basename(csv_file),
                                    mime="text/csv"
                                )
                        
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
    
    with tabs[1]:
        st.header("🔧 Selenium Script Generator")
        st.markdown("Generate Selenium automation scripts based on HTML in your documents")
        
        scenario = st.text_input(
            "Test Scenario",
            placeholder="e.g., Login Test, Add to Cart, Checkout Process"
        )
        
        url = st.text_input(
            "Application URL (Optional)",
            placeholder="https://example.com"
        )
        
        if st.button("Generate Selenium Script", type="primary", use_container_width=True):
            if not scenario:
                st.error("❌ Please enter a test scenario")
            else:
                with st.spinner(f"Generating Selenium script for '{scenario}'..."):
                    try:
                        sel_gen = SeleniumScriptGenerator(rag_system)
                        script_data = sel_gen.generate_selenium_script(
                            scenario,
                            url if url else None
                        )
                        
                        st.success("✅ Selenium script generated successfully")
                        
                        st.info(f"**Sources used:** {script_data['sources']}")
                        
                        st.code(script_data['script'], language='python')
                        
                        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                        script_file = f"test_{scenario.replace(' ', '_').lower()}_{timestamp}.py"
                        
                        st.download_button(
                            "📥 Download Script",
                            script_data['script'],
                            file_name=script_file,
                            mime="text/x-python"
                        )
                        
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
    
    with tabs[2]:
        st.header("❓ Ask Questions About Your Documents")
        st.markdown("Use RAG to query your project documentation")
        
        question = st.text_area(
            "Your Question",
            placeholder="e.g., What are the validation rules for discount codes?",
            height=100
        )
        
        if st.button("Get Answer", type="primary", use_container_width=True):
            if not question:
                st.error("❌ Please enter a question")
            else:
                with st.spinner("Searching documents..."):
                    try:
                        result = rag_system.rag_query(question, top_k=Config.TOP_K_RESULTS)
                        
                        st.markdown("### 📝 Answer:")
                        st.markdown(result['response'])
                        
                        st.markdown("---")
                        st.info(f"**📚 Sources:** {', '.join(result['sources'])}")
                        
                        with st.expander("📄 View Retrieved Documents"):
                            for i, doc in enumerate(result['retrieved_documents'], 1):
                                st.markdown(f"**Document {i}** (from {doc['source']}):")
                                st.text(doc['text'][:300] + "...")
                                st.markdown("---")
                        
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
    
    with tabs[3]:
        st.header("📊 System Information")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### Configuration")
            st.code(f"""
Embedding Model: {Config.EMBEDDING_MODEL}
LLM Model: {Config.LLM_MODEL}
Chunk Size: {Config.CHUNK_SIZE}
Chunk Overlap: {Config.CHUNK_OVERLAP}
Top K Results: {Config.TOP_K_RESULTS}
            """)
        
        with col2:
            st.markdown("### Directories")
            st.code(f"""
Documents: {Config.DOCUMENTS_DIR}
Output: {Config.OUTPUT_DIR}
Vector DB: {Config.VECTOR_DB_PATH}
            """)
        
        st.markdown("### Architecture")
        st.markdown("""
        ```
        USER (Streamlit UI)
              ↓
        Document Parser (HTML/PDF/TXT)
              ↓
        Embedding Model (HuggingFace)
              ↓
        Vector Database (FAISS)
              ↓
        RAG Retrieval System
              ↓
        Large Language Model
              ↓
        Test Case / Selenium Generator
        ```
        """)
        
        if os.path.exists("vector_db/faiss.index"):
            st.success("✅ Vector database is ready")
        else:
            st.warning("⚠️ Vector database not built yet")
        
        doc_count = len([f for f in os.listdir(Config.DOCUMENTS_DIR) if os.path.isfile(os.path.join(Config.DOCUMENTS_DIR, f))]) if os.path.exists(Config.DOCUMENTS_DIR) else 0
        st.info(f"📁 Documents in folder: {doc_count}")

if __name__ == "__main__":
    main()
