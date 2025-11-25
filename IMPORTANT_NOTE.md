# ⚠️ IMPORTANT: Model Loading Information

## First Time Model Loading

### What's Happening Now
The application is downloading and loading AI models for the first time. This process:

- **Downloads:** ~3-5 GB of AI models from HuggingFace
- **Time Required:** 15-30 minutes (depending on internet speed)
- **Memory Usage:** 6-8 GB RAM for the 7B parameter model
- **Progress:** Models are cached locally after first download

### Models Being Loaded
1. **Embedding Model:** sentence-transformers/all-MiniLM-L6-v2 (~90MB)
2. **LLM Model:** mistralai/Mistral-7B-Instruct-v0.1 (~14GB)

### Current Status
- ✅ Accelerate package installed
- ✅ Application started
- 🔄 Loading models (this takes time...)
- ⏳ Please wait 15-30 minutes

---

## Performance Considerations

### For CPU-Only Systems
The Mistral-7B model is quite large for CPU inference. You have two options:

#### Option 1: Wait for Current Model (Recommended for Learning)
- **Pro:** Full AI capabilities
- **Con:** Slow inference (10-30 seconds per query)
- **Memory:** Needs 6-8 GB RAM
- **Action:** Just wait for it to load

#### Option 2: Use a Smaller Model (Recommended for Production)
- **Pro:** Faster inference (2-5 seconds per query)
- **Con:** Slightly less capable
- **Memory:** Needs 2-4 GB RAM

To switch to a smaller model, edit `.env`:
```bash
# Option A: TinyLlama (1.1B parameters)
LLM_MODEL=TinyLlama/TinyLlama-1.1B-Chat-v1.0

# Option B: Phi-2 (2.7B parameters) 
LLM_MODEL=microsoft/phi-2

# Option C: Mistral-7B-Instruct-v0.2 (optimized)
LLM_MODEL=mistralai/Mistral-7B-Instruct-v0.2
```

---

## How to Check Progress

### View Real-time Logs
```bash
cd /home/suregowtham/qa
tail -f streamlit.log
```

### Check Application Status
```bash
ps aux | grep streamlit
```

### Monitor Memory Usage
```bash
free -h
```

### Check Downloaded Models
```bash
du -sh ~/.cache/huggingface/hub/
```

---

## Expected Timeline

### First Time Setup
```
Minute 0-2:   Application starts
Minute 2-5:   Embedding model loads (fast)
Minute 5-20:  LLM model downloads (if not cached)
Minute 20-25: LLM model loads into memory
Minute 25+:   Application ready to use
```

### Subsequent Runs
```
Minute 0-1:   Application starts
Minute 1-2:   Embedding model loads
Minute 2-5:   LLM model loads (from cache)
Minute 5+:    Application ready to use
```

---

## Troubleshooting

### If Application Crashes or Freezes

#### Out of Memory
**Symptoms:** Application stops, system becomes unresponsive
**Solution:** Use a smaller model (see Option 2 above)

```bash
# Stop current application
pkill -f streamlit

# Edit .env file
nano /home/suregowtham/qa/.env

# Change to:
LLM_MODEL=TinyLlama/TinyLlama-1.1B-Chat-v1.0

# Save and restart
cd /home/suregowtham/qa
nohup venv/bin/streamlit run app.py --server.headless=true --server.port=8501 --server.address=0.0.0.0 > streamlit.log 2>&1 &
```

#### Download Interrupted
**Symptoms:** Loading stops mid-way
**Solution:** Restart the application

```bash
pkill -f streamlit
cd /home/suregowtham/qa
nohup venv/bin/streamlit run app.py --server.headless=true --server.port=8501 --server.address=0.0.0.0 > streamlit.log 2>&1 &
```

#### Token Authentication Failed
**Symptoms:** "401 Unauthorized" or "Invalid token"
**Solution:** Check your HuggingFace token

```bash
cd /home/suregowtham/qa
cat .env | grep HUGGINGFACE_TOKEN
```

Make sure the token is valid at: https://huggingface.co/settings/tokens

---

## Alternative: Use OpenAI API Instead

If local model loading is too slow or resource-intensive, you can modify the code to use OpenAI's API:

### Install OpenAI Package
```bash
cd /home/suregowtham/qa
source venv/bin/activate
pip install openai
```

### Update .env
```bash
echo "OPENAI_API_KEY=your-openai-api-key" >> .env
```

### Modify src/rag_system.py
Replace the model loading section with OpenAI API calls. (Let me know if you want this modification)

---

## Recommended Models by Use Case

### For Learning/Demonstration
- **Mistral-7B-Instruct** (current) - Best quality, but slow on CPU
- Good for showing capabilities, not for production

### For Development/Testing
- **TinyLlama-1.1B** - Fast, good enough for testing
- **Phi-2 (2.7B)** - Balanced speed and quality

### For Production
- **OpenAI GPT-3.5/4** via API - Best performance
- **Mistral-7B** on GPU server - Best self-hosted option
- **Phi-2** on CPU - Best CPU-only option

---

## Current Configuration Check

Run this to see your current setup:
```bash
cd /home/suregowtham/qa
cat .env
echo "---"
free -h
echo "---"
lscpu | grep "Model name"
```

---

## Next Steps

### If You Want to Wait (Recommended)
1. Let the current model finish loading (15-30 min)
2. Models will be cached for future use
3. Application will be slower but fully functional

### If You Want Speed Now
1. Stop the application: `pkill -f streamlit`
2. Edit `.env` to use TinyLlama or Phi-2
3. Restart the application
4. Models will load in 2-5 minutes

---

## Status Check Commands

```bash
# Check if application is running
ps aux | grep streamlit

# Check HTTP status
curl -I http://localhost:8501

# View logs (live)
tail -f /home/suregowtham/qa/streamlit.log

# Check memory usage
free -h

# Check disk space
df -h

# See model download progress
watch -n 5 'du -sh ~/.cache/huggingface/hub/'
```

---

## Summary

✅ **Fixed Issues:**
- Added `accelerate` package
- Updated model loading for CPU compatibility
- Added device detection

⏳ **Current Status:**
- Application is starting
- Models are loading
- This is normal and expected

🎯 **What to Do:**
- **Option A:** Wait 15-30 minutes for models to load
- **Option B:** Switch to smaller model for faster results

📝 **Remember:**
- First run is always slower (downloads models)
- Subsequent runs are much faster (uses cache)
- Larger models = better quality but slower
- Smaller models = faster but less capable

---

*Last Updated: November 23, 2025*
