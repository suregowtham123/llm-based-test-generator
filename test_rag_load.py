"""Test RAG System Loading"""

from config.config import Config
from src.rag_system import RAGSystem

print("Testing RAG System initialization...")
print(f"Token: {Config.HUGGINGFACE_TOKEN[:20]}...")
print(f"Embedding Model: {Config.EMBEDDING_MODEL}")
print(f"LLM Model: {Config.LLM_MODEL}")

print("\nInitializing RAG System...")
rag = RAGSystem(
    Config.EMBEDDING_MODEL,
    Config.LLM_MODEL,
    Config.HUGGINGFACE_TOKEN
)

print("\n✓ RAG System initialized successfully!")
print(f"Generator available: {rag.generator is not None}")
