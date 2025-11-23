import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    HUGGINGFACE_TOKEN = os.getenv('HUGGINGFACE_TOKEN')
    EMBEDDING_MODEL = os.getenv('EMBEDDING_MODEL', 'sentence-transformers/all-MiniLM-L6-v2')
    LLM_MODEL = os.getenv('LLM_MODEL', 'mistralai/Mistral-7B-Instruct-v0.1')
    
    CHUNK_SIZE = 500
    CHUNK_OVERLAP = 50
    TOP_K_RESULTS = 5
    
    DOCUMENTS_DIR = 'documents'
    OUTPUT_DIR = 'output'
    VECTOR_DB_PATH = 'vector_db'
    
    @classmethod
    def validate(cls):
        if not cls.HUGGINGFACE_TOKEN:
            raise ValueError("HUGGINGFACE_TOKEN not set. Please check .env file")
        return True
