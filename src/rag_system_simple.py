"""Simplified RAG System using HuggingFace Inference API"""

import os
import pickle
from typing import List, Dict
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
import requests
import json

class RAGSystem:
    def __init__(self, embedding_model: str, llm_model: str, hf_token: str):
        self.embedding_model_name = embedding_model
        self.llm_model_name = llm_model
        self.hf_token = hf_token
        self.use_api = True  # Use HuggingFace Inference API instead of local model
        
        print("Loading embedding model...")
        self.embedding_model = SentenceTransformer(embedding_model)
        print("✓ Embedding model loaded")
        
        if self.use_api:
            print("Using HuggingFace Inference API for LLM (faster, no local download needed)")
            self.api_url = f"https://api-inference.huggingface.co/models/{llm_model}"
            self.headers = {"Authorization": f"Bearer {hf_token}"}
            print("✓ API configured")
        
        self.vector_db = None
        self.chunks = []
        self.index_path = "vector_db/faiss.index"
        self.chunks_path = "vector_db/chunks.pkl"
        
    def build_vector_db(self, chunks: List[Dict[str, str]]):
        print(f"Building vector database from {len(chunks)} chunks...")
        self.chunks = chunks
        
        texts = [chunk['text'] for chunk in chunks]
        embeddings = self.embedding_model.encode(texts, show_progress_bar=True)
        
        dimension = embeddings.shape[1]
        self.vector_db = faiss.IndexFlatL2(dimension)
        self.vector_db.add(embeddings.astype('float32'))
        
        os.makedirs("vector_db", exist_ok=True)
        faiss.write_index(self.vector_db, self.index_path)
        
        with open(self.chunks_path, 'wb') as f:
            pickle.dump(self.chunks, f)
        
        print(f"✓ Vector DB built with {len(chunks)} chunks")
    
    def load_vector_db(self):
        if os.path.exists(self.index_path) and os.path.exists(self.chunks_path):
            print("Loading existing vector database...")
            self.vector_db = faiss.read_index(self.index_path)
            with open(self.chunks_path, 'rb') as f:
                self.chunks = pickle.load(f)
            print(f"✓ Loaded vector DB with {len(self.chunks)} chunks")
            return True
        return False
    
    def retrieve(self, query: str, top_k: int = 5) -> List[Dict[str, str]]:
        if self.vector_db is None:
            raise ValueError("Vector DB not initialized. Build or load it first.")
        
        query_embedding = self.embedding_model.encode([query])
        distances, indices = self.vector_db.search(query_embedding.astype('float32'), top_k)
        
        results = []
        for idx, dist in zip(indices[0], distances[0]):
            if idx < len(self.chunks):
                results.append({
                    **self.chunks[idx],
                    'distance': float(dist)
                })
        
        return results
    
    def generate_response(self, query: str, context: str, max_length: int = 512) -> str:
        prompt = f"""Based ONLY on the following context from project documents, answer the question.
Do not add information that is not in the context.

Context:
{context}

Question: {query}

Answer:"""
        
        if self.use_api:
            # Use HuggingFace Inference API
            payload = {
                "inputs": prompt,
                "parameters": {
                    "max_new_tokens": max_length,
                    "temperature": 0.7,
                    "top_p": 0.9,
                    "return_full_text": False
                }
            }
            
            try:
                response = requests.post(self.api_url, headers=self.headers, json=payload, timeout=30)
                response.raise_for_status()
                result = response.json()
                
                if isinstance(result, list) and len(result) > 0:
                    answer = result[0].get('generated_text', '')
                    # Clean up the response
                    if "Answer:" in answer:
                        answer = answer.split("Answer:")[-1].strip()
                    return answer
                else:
                    return "Unable to generate response. Please try again."
            except requests.exceptions.Timeout:
                return "Request timed out. The model is loading, please try again in a moment."
            except Exception as e:
                return f"Error generating response: {str(e)}"
        
    def rag_query(self, query: str, top_k: int = 5) -> Dict[str, any]:
        retrieved_docs = self.retrieve(query, top_k)
        
        context = "\n\n".join([doc['text'] for doc in retrieved_docs])
        
        response = self.generate_response(query, context)
        
        return {
            'query': query,
            'response': response,
            'retrieved_documents': retrieved_docs,
            'sources': list(set([doc['source'] for doc in retrieved_docs]))
        }
