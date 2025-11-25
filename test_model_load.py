#!/usr/bin/env python3
"""Test script to verify model loading"""

import os
import sys
from dotenv import load_dotenv

load_dotenv()

print("=" * 60)
print("Testing Model Loading")
print("=" * 60)

# Test 1: Check HuggingFace token
print("\n1. Checking HuggingFace Token...")
hf_token = os.getenv('HUGGINGFACE_TOKEN')
if hf_token:
    print(f"   ✓ Token found: {hf_token[:10]}...")
else:
    print("   ✗ Token not found!")
    sys.exit(1)

# Test 2: Load embedding model
print("\n2. Loading Embedding Model...")
try:
    from sentence_transformers import SentenceTransformer
    embedding_model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
    print("   ✓ Embedding model loaded successfully")
    
    # Test embedding
    test_text = "This is a test sentence"
    embedding = embedding_model.encode([test_text])
    print(f"   ✓ Embedding test successful: shape {embedding.shape}")
except Exception as e:
    print(f"   ✗ Error loading embedding model: {e}")
    sys.exit(1)

# Test 3: Load LLM model
print("\n3. Loading LLM Model (TinyLlama)...")
print("   This may take 2-5 minutes for first download...")
try:
    from transformers import AutoTokenizer, AutoModelForCausalLM
    import torch
    
    model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
    
    print(f"   Loading tokenizer from {model_name}...")
    tokenizer = AutoTokenizer.from_pretrained(model_name, token=hf_token)
    print("   ✓ Tokenizer loaded")
    
    print(f"   Loading model from {model_name}...")
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"   Device: {device}")
    
    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        token=hf_token,
        torch_dtype=torch.float32,
        low_cpu_mem_usage=True
    )
    model.to(device)
    print("   ✓ LLM model loaded successfully")
    
    # Test generation
    print("\n4. Testing Text Generation...")
    test_prompt = "Hello, this is a test. Please respond with 'Model working'."
    inputs = tokenizer(test_prompt, return_tensors="pt")
    inputs = {k: v.to(device) for k, v in inputs.items()}
    
    with torch.no_grad():
        outputs = model.generate(**inputs, max_new_tokens=20)
    
    response = tokenizer.decode(outputs[0], skip_special_tokens=True)
    print(f"   ✓ Generation test successful")
    print(f"   Response: {response[:100]}...")
    
except Exception as e:
    print(f"   ✗ Error loading LLM model: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n" + "=" * 60)
print("✓ ALL TESTS PASSED! Models are working.")
print("=" * 60)
