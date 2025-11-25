import os
from dotenv import load_dotenv

# Load .env and override any existing environment variables
load_dotenv(override=True)

class Config:
    # HuggingFace token is optional - models work without it for public models
    HUGGINGFACE_TOKEN = os.getenv('HUGGINGFACE_TOKEN', '')
    EMBEDDING_MODEL = os.getenv('EMBEDDING_MODEL', 'sentence-transformers/all-MiniLM-L6-v2')
    LLM_MODEL = os.getenv('LLM_MODEL', 'google/flan-t5-base')
    
    CHUNK_SIZE = 500
    CHUNK_OVERLAP = 50
    TOP_K_RESULTS = 5
    
    DOCUMENTS_DIR = 'documents'
    OUTPUT_DIR = 'output'
    VECTOR_DB_PATH = 'vector_db'
    
    @classmethod
    def validate(cls):
        # No longer require HuggingFace token - public models work without it
        return True
