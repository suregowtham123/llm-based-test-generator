# 🔑 How to Get HuggingFace Credentials

## 📋 Step-by-Step Visual Guide

### What You Need
A **HuggingFace Access Token** to download AI models.

---

## 🎯 Step 1: Create HuggingFace Account

### Option A: If You DON'T Have an Account

1. **Go to:** [https://huggingface.co/join](https://huggingface.co/join)

2. **Sign Up Using:**
   - Email address, OR
   - GitHub account, OR
   - Google account

3. **Verify your email** (check inbox/spam)

### Option B: If You Already Have an Account

1. **Go to:** [https://huggingface.co/login](https://huggingface.co/login)
2. **Login** with your credentials

---

## 🔐 Step 2: Generate Access Token

### 2.1 Navigate to Settings

**Method 1 (Direct Link):**
- Click: [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)

**Method 2 (Manual Navigation):**
1. Click your **profile picture** (top right corner)
2. Click **"Settings"**
3. In left sidebar, click **"Access Tokens"**

### 2.2 Create New Token

1. Click **"New token"** button (blue button)

2. **Fill in the form:**
   ```
   Name: qa-automation
   (or any name you prefer)
   ```

3. **Select token type:**
   - Choose: **"Read"** access
   - ⚠️ DO NOT select "Write" (not needed)

4. Click **"Generate token"**

### 2.3 Copy Your Token

1. You'll see a token starting with `hf_`
   
   Example: `hf_AbCdEfGhIjKlMnOpQrStUvWxYz1234567890`

2. **IMMEDIATELY COPY THIS TOKEN**
   - Click the copy icon, OR
   - Select all and Ctrl+C (Cmd+C on Mac)

3. ⚠️ **IMPORTANT:** You won't be able to see this token again!
   - Save it temporarily in a notepad
   - You'll paste it into `.env` file in next step

---

## 💾 Step 3: Save Token to Project

### 3.1 Navigate to Project Directory

```bash
cd /home/suregowtham/qa
```

### 3.2 Create .env File

**Option A: Using Command Line**

```bash
# Create .env file
touch .env

# Open with text editor
nano .env
# OR
vi .env
```

**Option B: Using File Manager**
1. Open file manager
2. Navigate to `/home/suregowtham/qa`
3. Create new file named `.env`
4. Open with text editor

### 3.3 Add Token to .env File

**Copy and paste this template:**

```env
HUGGINGFACE_TOKEN=PASTE_YOUR_TOKEN_HERE
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
LLM_MODEL=mistralai/Mistral-7B-Instruct-v0.1
```

**Replace `PASTE_YOUR_TOKEN_HERE` with your actual token:**

```env
HUGGINGFACE_TOKEN=hf_AbCdEfGhIjKlMnOpQrStUvWxYz1234567890
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
LLM_MODEL=mistralai/Mistral-7B-Instruct-v0.1
```

**Save and close the file:**
- Nano: Press `Ctrl+X`, then `Y`, then `Enter`
- Vi: Press `Esc`, type `:wq`, press `Enter`

---

## ✅ Step 4: Verify Setup

### 4.1 Check .env File Exists

```bash
ls -la .env
```

**Expected output:**
```
-rw-rw-r-- 1 user user 180 Nov 23 10:00 .env
```

### 4.2 Verify Contents (Optional)

```bash
cat .env
```

**Should show:**
```
HUGGINGFACE_TOKEN=hf_your_token_here
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
LLM_MODEL=mistralai/Mistral-7B-Instruct-v0.1
```

### 4.3 Test Configuration

```bash
python3 -c "from config.config import Config; Config.validate(); print('✅ Configuration is valid!')"
```

**Expected output:**
```
✅ Configuration is valid!
```

**If you see errors:** Check that:
- `.env` file is in project root (`/home/suregowtham/qa/`)
- Token starts with `hf_`
- No extra spaces around `=`
- No quotes around the token value

---

## 🔍 Troubleshooting

### Problem: "HUGGINGFACE_TOKEN not set"

**Cause:** `.env` file not found or empty

**Solution:**
```bash
# Check file exists
ls -la /home/suregowtham/qa/.env

# Check contents
cat /home/suregowtham/qa/.env

# Recreate if needed
cd /home/suregowtham/qa
nano .env
# Then add token
```

---

### Problem: "Invalid token"

**Cause:** Token is incorrect or expired

**Solution:**
1. Go back to [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
2. Delete old token (if visible)
3. Create new token
4. Copy new token
5. Update `.env` file

---

### Problem: Token not recognized

**Cause:** Formatting issues in `.env` file

**Check for:**
- ❌ Extra spaces: `HUGGINGFACE_TOKEN = hf_abc` (wrong)
- ✅ No spaces: `HUGGINGFACE_TOKEN=hf_abc` (correct)
- ❌ Quotes: `HUGGINGFACE_TOKEN="hf_abc"` (wrong)
- ✅ No quotes: `HUGGINGFACE_TOKEN=hf_abc` (correct)
- ❌ Extra newlines at end
- ✅ Clean file

**Correct format:**
```env
HUGGINGFACE_TOKEN=hf_AbCdEfGhIjKlMnOpQrStUvWxYz1234567890
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
LLM_MODEL=mistralai/Mistral-7B-Instruct-v0.1
```

---

## 🔐 Security Best Practices

### DO:
✅ Keep token private  
✅ Store in `.env` file only  
✅ Add `.env` to `.gitignore`  
✅ Use "Read" access only  
✅ Revoke token if compromised  

### DON'T:
❌ Share token publicly  
❌ Commit `.env` to git  
❌ Post token in forums/chat  
❌ Use "Write" access unnecessarily  
❌ Email token to others  

---

## 📸 Visual Reference

### What You'll See on HuggingFace

**1. Settings Page:**
```
┌─────────────────────────────────┐
│  Settings                        │
├─────────────────────────────────┤
│  Profile                         │
│  Account                         │
│  Access Tokens          ← Click │
│  Billing                         │
└─────────────────────────────────┘
```

**2. Access Tokens Page:**
```
┌─────────────────────────────────────────┐
│  Access Tokens                           │
├─────────────────────────────────────────┤
│  [+ New token]  ← Click this button     │
│                                          │
│  Your tokens will appear here           │
└─────────────────────────────────────────┘
```

**3. Create Token Form:**
```
┌─────────────────────────────────────────┐
│  Create new token                        │
├─────────────────────────────────────────┤
│  Name: [qa-automation        ]          │
│                                          │
│  Type: ○ Write                          │
│        ● Read   ← Select this           │
│        ○ Fine-grained                   │
│                                          │
│  [Generate token]                       │
└─────────────────────────────────────────┘
```

**4. Token Generated:**
```
┌─────────────────────────────────────────┐
│  Your new token                          │
├─────────────────────────────────────────┤
│  hf_AbCdEfGhIjKlMnOpQrStUvWxYz1234...  │
│  [📋 Copy]  ← Click to copy             │
│                                          │
│  ⚠️ Make sure to copy your token.       │
│     You won't be able to see it again!  │
└─────────────────────────────────────────┘
```

---

## ⏱️ Time Required

| Step | Time |
|------|------|
| Create account | 2 minutes |
| Generate token | 1 minute |
| Save to .env | 1 minute |
| Verify setup | 30 seconds |
| **Total** | **~5 minutes** |

---

## 📞 Need More Help?

### Official Resources
- HuggingFace Docs: https://huggingface.co/docs
- Token Documentation: https://huggingface.co/docs/hub/security-tokens

### Project Support
- Check: `SETUP_GUIDE.md` for detailed setup
- Check: `README.md` for troubleshooting
- Verify: All steps completed correctly

---

## ✅ Quick Checklist

Before moving on, verify:

- [ ] HuggingFace account created
- [ ] Access token generated (starts with `hf_`)
- [ ] Token copied to clipboard
- [ ] `.env` file created in `/home/suregowtham/qa/`
- [ ] Token pasted into `.env` file
- [ ] File saved
- [ ] Configuration validated (no errors)

**If all checked, you're ready to run the application! 🎉**

---

## 🚀 Next Steps

Now that you have credentials:

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   streamlit run app.py
   ```

3. **Start using:**
   - Upload documents
   - Generate test cases
   - Create Selenium scripts

**Enjoy your RAG QA Automation System! 🤖✨**
