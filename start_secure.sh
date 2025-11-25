#!/bin/bash
# Start Streamlit with localhost-only access (more secure)

cd /home/suregowtham/qa
source venv/bin/activate

echo "🔒 Starting application in localhost-only mode..."
echo "   (Only accessible from this computer)"
echo ""

streamlit run demo_app.py --server.address localhost --server.port 8501

echo ""
echo "✅ Application running at: http://localhost:8501"
echo "🔒 Not accessible from external network"
