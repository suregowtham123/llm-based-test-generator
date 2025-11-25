"""RAG System using Local HuggingFace Models - No API Key Required"""

import os
import pickle
from typing import List, Dict
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss

class RAGSystem:
    def __init__(self, embedding_model: str, llm_model: str, hf_token: str):
        self.embedding_model_name = embedding_model
        self.llm_model_name = llm_model
        self.hf_token = hf_token
        
        print("Loading embedding model...")
        self.embedding_model = SentenceTransformer(embedding_model)
        print("✓ Embedding model loaded")
        
        # Use retrieval-based responses - no heavy LLM needed
        self.generator = None
        print("✓ RAG System ready (retrieval-based mode)")
        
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
        # Smart retrieval-based response - extracts relevant information from context
        if not context or len(context.strip()) == 0:
            return "No relevant information found in the documents."
        
        # Extract key sentences that are most relevant to the query
        query_lower = query.lower()
        sentences = [s.strip() for s in context.replace('\n', '. ').split('.') if s.strip()]
        
        # Score sentences based on keyword overlap with query
        query_words = set(query_lower.split())
        scored_sentences = []
        for sentence in sentences:
            sentence_words = set(sentence.lower().split())
            overlap = len(query_words & sentence_words)
            if overlap > 0 or len(sentence) > 20:
                scored_sentences.append((overlap, sentence))
        
        # Sort by relevance and take top sentences
        scored_sentences.sort(key=lambda x: x[0], reverse=True)
        relevant_sentences = [s[1] for s in scored_sentences[:10]]
        
        if relevant_sentences:
            response = "Based on the retrieved documents:\n\n"
            response += ". ".join(relevant_sentences[:5]) + "."
            if len(relevant_sentences) > 5:
                response += "\n\nAdditional relevant information:\n" + ". ".join(relevant_sentences[5:10]) + "."
            return response
        else:
            return f"Retrieved context: {context[:800]}..."
        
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
