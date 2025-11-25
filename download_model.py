#!/usr/bin/env python3
"""Download google/flan-t5-base model"""

from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import time
import sys

def download_model():
    model_name = "google/flan-t5-base"
    
    print("=" * 60)
    print("Starting model download: google/flan-t5-base")
    print("Expected size: ~900MB")
    print("=" * 60)
    print()
    
    start_time = time.time()
    
    try:
        # Download tokenizer
        print("Step 1/2: Downloading tokenizer...")
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        elapsed = time.time() - start_time
        print(f"✓ Tokenizer downloaded successfully ({elapsed:.1f}s)")
        print()
        
        # Download model
        print("Step 2/2: Downloading model weights (~900MB)...")
        print("This may take 3-10 minutes depending on your internet speed...")
        print()
        
        model = AutoModelForSeq2SeqLM.from_pretrained(
            model_name,
            low_cpu_mem_usage=True
        )
        
        total_elapsed = time.time() - start_time
        minutes = int(total_elapsed // 60)
        seconds = int(total_elapsed % 60)
        
        print()
        print("=" * 60)
        print(f"✓✓✓ SUCCESS! Model downloaded completely")
        print(f"Time taken: {minutes}m {seconds}s")
        print("=" * 60)
        print()
        
        # Test the model
        print("Testing model with a quick inference...")
        from transformers import pipeline
        generator = pipeline("text2text-generation", model=model, tokenizer=tokenizer)
        result = generator("translate English to French: Hello world", max_length=20)
        print(f"✓ Model test successful: {result}")
        print()
        print("✓ Model is ready to use!")
        
        return True
        
    except KeyboardInterrupt:
        print("\n⚠ Download interrupted by user")
        return False
    except Exception as e:
        print(f"\n✗ ERROR: {type(e).__name__}")
        print(f"Details: {str(e)[:300]}")
        return False

if __name__ == "__main__":
    success = download_model()
    sys.exit(0 if success else 1)
