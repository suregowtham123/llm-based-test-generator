# 🚀 Quick Setup Guide

## Step-by-Step Instructions for Getting HuggingFace Token

### 1️⃣ Create HuggingFace Account (if you don't have one)

1. Go to [https://huggingface.co/join](https://huggingface.co/join)
2. Sign up with email or GitHub
3. Verify your email

### 2️⃣ Generate Access Token

1. **Login to HuggingFace**
   - Go to [https://huggingface.co/](https://huggingface.co/)
   - Click on your profile picture (top right)

2. **Navigate to Settings**
   - Click **"Settings"** from dropdown menu
   - Or go directly to [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)

3. **Create New Token**
   - Click **"New token"** button
   - Give it a name: `qa-automation` (or any name you like)
   - Select **"Read"** access (this is sufficient for our project)
   - Click **"Generate token"**

4. **Copy Your Token**
   - You'll see a token starting with `hf_`
   - Example: `hf_AbCdEfGhIjKlMnOpQrStUvWxYz1234567890`
   - **IMPORTANT:** Copy this token immediately (you won't see it again!)

### 3️⃣ Configure Project

1. **Create .env file in project root:**
   ```bash
   cd /home/suregowtham/qa
   touch .env
   ```

2. **Open .env file and add:**
   ```env
   HUGGINGFACE_TOKEN=hf_YOUR_ACTUAL_TOKEN_HERE
   EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
   LLM_MODEL=mistralai/Mistral-7B-Instruct-v0.1
   ```

3. **Replace `hf_YOUR_ACTUAL_TOKEN_HERE` with your actual token**

### 4️⃣ Verify Setup

Run this command to verify:
```bash
python3 -c "from config.config import Config; Config.validate(); print('✅ Configuration is valid!')"
```

If you see "✅ Configuration is valid!" - you're ready!

---

## 🎯 Complete Installation Commands

```bash
# 1. Navigate to project
cd /home/suregowtham/qa

# 2. Create virtual environment (optional but recommended)
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create .env file (use the token from HuggingFace)
cat > .env << 'EOF'
HUGGINGFACE_TOKEN=hf_YOUR_TOKEN_HERE
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
LLM_MODEL=mistralai/Mistral-7B-Instruct-v0.1
EOF

# 5. Add sample documents to documents/ folder
# (create your own or use samples)

# 6. Run the application
streamlit run app.py
# OR
python main.py
```

---

## 📝 Example .env File

```env
# HuggingFace Token (Replace with your actual token)
HUGGINGFACE_TOKEN=hf_AbCdEfGhIjKlMnOpQrStUvWxYz1234567890

# Model Configuration (Keep these as-is or customize)
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
LLM_MODEL=mistralai/Mistral-7B-Instruct-v0.1
```

---

## 🔍 Where to Find Your Token

**Visual Guide:**

1. **HuggingFace Homepage** → Profile Icon (top right) → Settings
2. **Settings Page** → Left sidebar → "Access Tokens"
3. **Access Tokens Page** → "New token" button
4. **Create Token** → Name it → Select "Read" → Generate
5. **Copy Token** → Paste in `.env` file

**Direct Link:** [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)

---

## ⚠️ Important Notes

### Security
- ❌ **NEVER** commit `.env` file to Git
- ❌ **NEVER** share your token publicly
- ✅ Keep token private
- ✅ Use `.gitignore` to exclude `.env`

### Token Permissions
- **Read access** is sufficient for this project
- You don't need "Write" access
- You don't need "Fine-grained" tokens

### Troubleshooting

**Problem:** "HUGGINGFACE_TOKEN not set"
**Solution:** 
- Check `.env` file exists in project root
- Verify no spaces around `=` in `.env`
- Ensure token starts with `hf_`

**Problem:** "Invalid token"
**Solution:**
- Copy token again from HuggingFace
- Make sure you didn't include extra spaces
- Verify token is still active (not revoked)

**Problem:** "Model download failed"
**Solution:**
- Check internet connection
- Verify token has "Read" permission
- Try again (first download may be slow)

---

## 🎓 For Students/Assignment

### What to Submit:

1. **Project Files** (without `.env`)
2. **README.md** (documentation)
3. **Screenshots** of:
   - HuggingFace token generation
   - Application running
   - Generated test cases
   - Generated Selenium scripts

### How to Get Token (Simple Steps):

```
1. Go to: huggingface.co
2. Sign up/Login
3. Click profile → Settings → Access Tokens
4. Create new token (Read access)
5. Copy token (starts with hf_)
6. Paste in .env file
```

### Demo Data:

Create a file `documents/sample_spec.txt`:

```
User Login Feature

Username Field: 
- ID: username
- Type: text
- Required: yes
- Max length: 50

Password Field:
- ID: password
- Type: password
- Required: yes
- Min length: 8

Login Button:
- ID: loginBtn
- Type: submit

Test Scenarios:
1. Valid login with correct credentials
2. Invalid login with wrong password
3. Empty username validation
4. Empty password validation
```

---

## 🎉 Ready to Start!

Once setup is complete:

```bash
# Run Streamlit UI (recommended)
streamlit run app.py

# OR run CLI
python main.py
```

Your application will be ready at `http://localhost:8501`

---

## 📞 Need Help?

1. Check `README.md` for detailed documentation
2. Review troubleshooting section above
3. Verify all steps were followed correctly
4. Check Python version: `python3 --version` (need 3.8+)
