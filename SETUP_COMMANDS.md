# FloatChat AI - Complete Setup Commands

## 📋 All Commands You Need (Copy & Paste Ready)

### 1️⃣ Upload to GitHub (First Time)

**Step 1: Initialize Git**
```bash
git init
```

**Step 2: Add all files**
```bash
git add .
```

**Step 3: Make first commit**
```bash
git commit -m "Initial commit: FloatChat AI project"
```

**Step 4: Create main branch**
```bash
git branch -M main
```

**Step 5: Connect to GitHub (replace YOUR_USERNAME and YOUR_REPO_NAME)**
```bash
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
```

**Step 6: Push to GitHub**
```bash
git push -u origin main
```

---

## 🚀 For Your Friend - Running the Project

### Step 1: Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

### Step 2: Create Virtual Environment

**On Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**On Mac/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Set Up Environment Variables
```bash
# Copy the example file
cp .env.example .env

# Then edit .env file and add your API keys
# Use notepad, nano, vim, or any text editor:
nano .env
```

### Step 5: Create Vector Database Index
```bash
python store_index.py
```

### Step 6: Run the Application
```bash
python app.py
```

### Step 7: Open in Browser
```
http://localhost:8080
```

---

## 🔄 Daily Use Commands (After Initial Setup)

**Activate virtual environment:**
```bash
# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

**Run the app:**
```bash
python app.py
```

**Stop the app:**
```
Press Ctrl + C in terminal
```

**Deactivate virtual environment:**
```bash
deactivate
```

---

## 🔧 Updating Code (For You)

**Check status:**
```bash
git status
```

**Add changes:**
```bash
git add .
```

**Commit changes:**
```bash
git commit -m "Description of what you changed"
```

**Push to GitHub:**
```bash
git push
```

---

## 📥 Getting Updates (For Your Friend)

**Pull latest changes:**
```bash
git pull origin main
```

**If new dependencies were added:**
```bash
pip install -r requirements.txt
```

---

## 🛠️ Troubleshooting Commands

**Check Python version:**
```bash
python --version
```

**Check if virtual environment is active:**
```bash
# You should see (.venv) at the start of your terminal line
```

**Reinstall all dependencies:**
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

**Check if port 8080 is in use (Linux/Mac):**
```bash
lsof -i :8080
```

**Check if port 8080 is in use (Windows):**
```bash
netstat -ano | findstr :8080
```

**Kill process on port 8080 (if needed):**
```bash
# Linux/Mac
kill -9 <PID>

# Windows (run as administrator)
taskkill /PID <PID> /F
```

---

## 📝 Quick Reference

**Project Structure:**
```
FloatChat-AI/
├── app.py              # Main Flask app - run this
├── store_index.py      # Run once to create database
├── requirements.txt    # All dependencies
├── .env               # Your API keys (don't share!)
├── .env.example       # Template for API keys
├── data/              # ARGO ocean data
├── src/               # Source code
├── templates/         # HTML files
└── static/            # CSS files
```

**Important Files:**
- `.env` - Contains your API keys (NEVER commit this to GitHub)
- `.env.example` - Template showing what keys are needed
- `requirements.txt` - List of Python packages needed
- `app.py` - Main application file
- `store_index.py` - Creates the vector database

---

## 🔑 Getting API Keys

**Pinecone API Key:**
1. Go to https://www.pinecone.io/
2. Sign up for free account
3. Create a new project
4. Copy your API key from dashboard

**Google Gemini API Key:**
1. Go to https://makersuite.google.com/app/apikey
2. Sign in with Google account
3. Click "Create API Key"
4. Copy the key

---

## ✅ Checklist for Your Friend

- [ ] Python 3.8+ installed
- [ ] Git installed
- [ ] Repository cloned
- [ ] Virtual environment created and activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] `.env` file created with API keys
- [ ] Vector database created (`python store_index.py`)
- [ ] App running (`python app.py`)
- [ ] Browser opened to http://localhost:8080

---

**Need Help?** Check the main README.md file or create an issue on GitHub!
