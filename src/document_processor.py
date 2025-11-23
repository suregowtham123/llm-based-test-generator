import os
from typing import List, Dict
from bs4 import BeautifulSoup
from docx import Document
import PyPDF2

class DocumentProcessor:
    def __init__(self, documents_dir: str):
        self.documents_dir = documents_dir
        
    def load_all_documents(self) -> List[Dict[str, str]]:
        documents = []
        
        if not os.path.exists(self.documents_dir):
            print(f"Documents directory not found: {self.documents_dir}")
            return documents
        
        for filename in os.listdir(self.documents_dir):
            filepath = os.path.join(self.documents_dir, filename)
            
            if not os.path.isfile(filepath):
                continue
                
            try:
                content = self._read_file(filepath, filename)
                if content:
                    documents.append({
                        'filename': filename,
                        'content': content,
                        'filepath': filepath
                    })
                    print(f"Loaded: {filename}")
            except Exception as e:
                print(f"Error loading {filename}: {str(e)}")
        
        return documents
    
    def _read_file(self, filepath: str, filename: str) -> str:
        ext = filename.lower().split('.')[-1]
        
        if ext in ['html', 'htm']:
            return self._read_html(filepath)
        elif ext in ['txt', 'md']:
            return self._read_text(filepath)
        elif ext == 'pdf':
            return self._read_pdf(filepath)
        elif ext in ['doc', 'docx']:
            return self._read_docx(filepath)
        else:
            print(f"Unsupported file type: {ext}")
            return ""
    
    def _read_html(self, filepath: str) -> str:
        with open(filepath, 'r', encoding='utf-8') as f:
            soup = BeautifulSoup(f.read(), 'html.parser')
            return soup.get_text(separator='\n', strip=True)
    
    def _read_text(self, filepath: str) -> str:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    
    def _read_pdf(self, filepath: str) -> str:
        text = []
        with open(filepath, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                text.append(page.extract_text())
        return '\n'.join(text)
    
    def _read_docx(self, filepath: str) -> str:
        doc = Document(filepath)
        return '\n'.join([para.text for para in doc.paragraphs])
    
    def chunk_documents(self, documents: List[Dict[str, str]], 
                       chunk_size: int = 500, 
                       overlap: int = 50) -> List[Dict[str, str]]:
        chunks = []
        
        for doc in documents:
            content = doc['content']
            words = content.split()
            
            for i in range(0, len(words), chunk_size - overlap):
                chunk_text = ' '.join(words[i:i + chunk_size])
                
                if len(chunk_text.strip()) > 0:
                    chunks.append({
                        'text': chunk_text,
                        'source': doc['filename'],
                        'chunk_id': f"{doc['filename']}_chunk_{len(chunks)}"
                    })
        
        return chunks
