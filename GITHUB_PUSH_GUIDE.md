# GitHub Push Guide

## ✅ Pre-Push Checklist

All build artifacts and temporary files are now properly excluded via `.gitignore`:

### Excluded Files (NOT pushed to GitHub):
- ✅ Virtual environments: `venv/`, `env/`
- ✅ Python cache: `__pycache__/`, `*.pyc`
- ✅ Compiled binaries: `*.exe`, `*.o`, `countdown_timer_qt`, `countdown_timer_sfml`
- ✅ Qt build files: `*.moc`, `*.pro`, `Makefile`, `moc_*.cpp`
- ✅ Personal data: `.env`, `chat_history/`, `user_data/`
- ✅ IDE files: `.vscode/`, `.idea/`
- ✅ OS files: `.DS_Store`, `Thumbs.db`

### Included Files (WILL be pushed):
- ✅ Source code: `*.cpp`, `*.py`, `*.html`, `*.css`, `*.js`
- ✅ Documentation: `README.md`, `PRACTICAL*.txt`
- ✅ Build scripts: `compile*.sh`, `compile*.bat`, `run*.sh`
- ✅ Dependencies: `requirements.txt`
- ✅ Data files: CSV datasets
- ✅ Configuration: `.gitignore`

---

## 📦 How to Push to GitHub

### Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `capstone-radha` (or your choice)
3. Description: "College practicals: Movie recommendations, Face detection, AI chatbot, Countdown timer"
4. Choose **Public** or **Private**
5. **DO NOT** initialize with README (we already have one)
6. Click **Create repository**

### Step 2: Add Files to Git

```bash
cd /home/atharva/Work/capstoneradha

# Stage all files (gitignore will exclude build artifacts)
git add .

# Check what will be committed
git status

# Verify no build files are staged
git status | grep -E "countdown_timer_qt$|\.o$|\.moc$|venv/"
# (should return nothing if gitignore is working)
```

### Step 3: Commit Your Changes

```bash
# Create initial commit
git commit -m "Initial commit: 4 college practicals

- Practical 1: Netflix-style movie recommendation system (Flask + ML)
- Practical 2: Face detection with OpenCV (webcam + upload)
- Practical 3: AI chatbot with Gemini API (tkinter GUI)
- Practical 4: Cross-platform countdown timer (C++ Qt)

All projects documented with theory files and setup instructions."
```

### Step 4: Connect to GitHub

```bash
# Add your GitHub repository as remote (replace USERNAME and REPO)
git remote add origin https://github.com/USERNAME/REPO.git

# Verify remote is set
git remote -v
```

### Step 5: Push to GitHub

```bash
# Push to main branch
git branch -M main
git push -u origin main

# Enter GitHub username and password/token when prompted
```

---

## 🔑 Authentication Options

### Option A: Personal Access Token (Recommended)

1. Go to GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token (classic)
3. Select scopes: `repo` (full control of private repositories)
4. Copy token and use it as password when pushing

### Option B: SSH Key

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your_email@example.com"

# Copy public key
cat ~/.ssh/id_ed25519.pub

# Add to GitHub: Settings → SSH Keys → New SSH key
# Then use SSH URL instead:
git remote set-url origin git@github.com:USERNAME/REPO.git
```

---

## 🧪 Windows Users: Setup Instructions

### For Your Friend on Windows:

1. **Clone the repository:**
   ```cmd
   git clone https://github.com/USERNAME/REPO.git
   cd REPO
   ```

2. **Practical 1-3 (Python projects):**
   ```cmd
   cd practical1
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   python app.py
   ```

3. **Practical 4 (Qt C++ timer):**
   ```cmd
   cd practical4
   
   REM Install Qt first from https://www.qt.io/download
   REM Add Qt bin to PATH (e.g., C:\Qt\5.15.2\mingw81_64\bin)
   
   compile_qt.bat
   countdown_timer_qt.exe
   ```

---

## ✅ Verification Commands

Before pushing, verify everything is correct:

```bash
# Check gitignore is working
cd /home/atharva/Work/capstoneradha
git status --ignored | grep "Ignored files"

# Verify no binaries staged
git diff --cached --name-only | grep -E "\.o$|\.exe$|countdown_timer_qt$"

# Check repository size (should be < 50MB)
du -sh .git

# List all files that will be pushed
git ls-files
```

---

## 🚨 Important Notes

1. **Never commit `.env` files** - Contains API keys (already in .gitignore)
2. **Virtual environments are NOT portable** - Each user must recreate
3. **Compiled binaries excluded** - Each user must compile Qt timer
4. **Personal data excluded** - Chat history and user preferences
5. **Build artifacts excluded** - .o, .moc, Makefile files

---

## 📝 Quick Commands Reference

```bash
# Check status
git status

# Add specific file
git add <filename>

# Add all files
git add .

# Commit
git commit -m "Your message"

# Push
git push origin main

# Pull latest changes
git pull origin main

# View commit history
git log --oneline

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Remove file from staging
git restore --staged <filename>
```

---

## 🎯 What Others Will See on GitHub

When someone visits your repository, they'll see:

```
capstone-radha/
├── README.md                    ← Setup instructions
├── .gitignore                   ← Exclusion rules
├── practical1/
│   ├── app.py                   ← Source code
│   ├── requirements.txt         ← Python dependencies
│   ├── PRACTICAL1.txt          ← Theory document
│   └── README.md               ← Specific instructions
├── practical2/                  ← Face detection
├── practical3/                  ← AI chatbot  
└── practical4/                  ← Countdown timer
    ├── countdown_timer_qt.cpp  ← Qt source code
    ├── compile_qt.bat          ← Windows build script
    ├── compile_qt.sh           ← Linux build script
    └── PRACTICAL4.txt          ← Theory document
```

**NOT visible:** venv/, *.o, *.exe, Makefile, .env, chat_history/

---

## 🎉 Success!

Once pushed, your repository will be accessible at:
`https://github.com/USERNAME/REPO`

Share this URL with your friend, and they can clone and set up all practicals following the README instructions.
