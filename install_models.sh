#!/bin/bash

echo "🚀 Installing AI Models for RAG QA Automation System"
echo "=================================================="
echo ""
echo "This will install:"
echo "  - PyTorch (CPU version)"
echo "  - Transformers"
echo "  - Sentence Transformers"
echo "  - FAISS"
echo "  - Other AI packages"
echo ""
echo "⏱️  Estimated time: 15-20 minutes"
echo "📦 Download size: ~2-3GB"
echo "💾 Installed size: ~15GB"
echo ""

cd /home/suregowtham/qa
source venv/bin/activate

echo "📥 Step 1/5: Installing PyTorch (CPU version)..."
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

echo ""
echo "📥 Step 2/5: Installing Transformers..."
pip install transformers

echo ""
echo "📥 Step 3/5: Installing Sentence Transformers..."
pip install sentence-transformers

echo ""
echo "📥 Step 4/5: Installing FAISS..."
pip install faiss-cpu

echo ""
echo "📥 Step 5/5: Installing remaining packages..."
pip install huggingface-hub selenium webdriver-manager

echo ""
echo "✅ Installation complete!"
echo ""
echo "🚀 To start the full application:"
echo "   cd /home/suregowtham/qa"
echo "   source venv/bin/activate"
echo "   streamlit run app.py"
echo ""
echo "🌐 The demo app is already running at: http://localhost:8501"
