# Capstone Radha - Setup Instructions

This project contains 4 practical applications. Follow the instructions below
to set up and run each practical on your system.

## ⚠️ IMPORTANT: Virtual Environments Are NOT Portable!

**DO NOT copy venv/ folders between machines or operating systems!**

Virtual environments contain:
- Absolute paths specific to your system
- Platform-specific binaries (Linux binaries won't work on Windows)
- Hardcoded Python interpreter locations

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Web browser (Chrome, Firefox, Edge, etc.)

---

## Practical 1: Netflix Movie Recommendation System 🎬

**Technology**: Python, Flask, scikit-learn, pandas, TMDB API

**Location**: `practical1/`

**Features**:
- Content-based filtering using TF-IDF and cosine similarity
- Collaborative filtering with user preferences
- Watch history, favorites, and ratings system
- TMDB API integration for movie posters
- Interactive Flask web interface

**Run**:
```bash
cd practical1
source venv/bin/activate
python app.py
# Visit http://localhost:5000
```

---

## Practical 2: Face Detection System 👤

**Technology**: Python, Flask, OpenCV, Haar Cascades

## Quick Start Guide

### For Windows Users:

```cmd
# Navigate to any practical folder
cd practical1

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

### For Linux/Mac Users:

```bash
# Navigate to any practical folder
cd practical1

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python3 app.py
```

---

## Practical 1: Movie Recommendation System 🎬

**Port:** 5000  
**URL:** http://localhost:5000

```bash
cd practical1
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

**Features:**
- Content-based movie recommendations
- User preferences (favorites, ratings, watch history)
- TMDB integration for movie posters
- Search and filter movies

---

## Practical 2: Face Detection System 👤

**Port:** 5001  
**URL:** http://localhost:5001

```bash
cd practical2
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

**Features:**
- Real-time webcam face detection
- Image upload and face detection
- Detects faces, eyes, and smiles
- Uses OpenCV Haar Cascades

**Note for Linux users:**
If you encounter camera access issues:
```bash
sudo usermod -a -G video $USER
# Log out and log back in
```

---

## Practical 3: AI Chatbot with GUI 🤖

**Requirement:** Google Gemini API Key

### Step 1: Get API Key
1. Go to https://makersuite.google.com/app/apikey
2. Create a new API key
3. Copy the key

### Step 2: Setup
```bash
cd practical3
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Step 3: Configure API Key
Create a file named `.env` in the practical3 folder:
```
GEMINI_API_KEY=your_api_key_here
```

### Step 4: Run
```bash
python chatbot.py
```

**Features:**
- AI-powered conversations using Google Gemini
- Modern chat bubble UI
- Chat history persistence
- Context-aware responses

---

## Practical 4: Countdown Timer ⏱️

**Technology**: C++, Qt5 Framework (Cross-platform)

**Location**: `practical4/`

### Recommended: Qt C++ Version (Cross-platform)

**Linux:**
```bash
cd practical4

# Install Qt5 development tools
sudo apt-get install qtbase5-dev qt5-qmake qtbase5-dev-tools

# Compile
chmod +x compile_qt.sh
./compile_qt.sh

# Run (use wrapper if snap conflicts occur)
./run_qt.sh
# OR directly: ./countdown_timer_qt
```

**Windows:**
```cmd
cd practical4

REM Install Qt5 first:
REM 1. Download Qt from https://www.qt.io/download-qt-installer
REM 2. Install Qt 5.15+ with MinGW or MSVC compiler
REM 3. Add Qt bin folder to PATH (e.g., C:\Qt\5.15.2\mingw81_64\bin)

REM Compile
compile_qt.bat

REM Run
countdown_timer_qt.exe
```

**macOS:**
```bash
cd practical4

# Install Qt5
brew install qt@5
export PATH="/usr/local/opt/qt@5/bin:$PATH"

# Compile
chmod +x compile_qt.sh
./compile_qt.sh

# Run
./countdown_timer_qt
```

**Features:**
- Set custom countdown timers (hours, minutes, seconds)
- LCD-style digital display with dark theme
- Start, Pause/Resume, Reset controls
- Visual alert dialog when timer completes
- Native performance, no browser needed
- Professional cross-platform GUI

---

## Troubleshooting

### Issue: "Module not found" error
**Solution:** Make sure virtual environment is activated and dependencies installed:
```bash
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### Issue: Port already in use
**Solution:** Stop the running application or use a different port:
```python
app.run(debug=True, port=5003)  # Change port number
```

### Issue: Camera not working (Practical 2)
**Solution:** 
- Check camera permissions in your OS settings
- Close other applications using the camera
- Try a different camera index in the code

### Issue: API key not working (Practical 3)
**Solution:**
- Verify the API key is correct in `.env` file
- Check for extra spaces or quotes
- Ensure API is enabled in Google Cloud Console
- Check API quota limits

### Issue: GTK/Qt compilation errors (Practical 4)
**Solution:**
- Use the Flask web version instead (cross-platform)
- Install development libraries for GTK/Qt
- Check compiler installation (g++, qmake)

---

## File Structure

```
capstoneradha/
├── practical1/
│   ├── app.py
│   ├── recommendation_engine.py
│   ├── user_preferences.py
│   ├── tmdb_images.py
│   ├── templates/
│   ├── tmdb_5000_movies.csv
│   ├── tmdb_5000_credits.csv
│   ├── requirements.txt
│   └── PRACTICAL1.txt
├── practical2/
│   ├── app.py
│   ├── face_detector.py
│   ├── templates/
│   ├── requirements.txt
│   └── PRACTICAL2.txt
├── practical3/
│   ├── chatbot.py
│   ├── .env (create this)
│   ├── requirements.txt
│   └── PRACTICAL3.txt
└── practical4/
    ├── app.py (Flask)
    ├── countdown_timer.cpp (GTK)
    ├── countdown_timer_qt.cpp (Qt)
    ├── templates/
    ├── requirements.txt
    └── PRACTICAL4.txt
```

---

## Important Notes

1. **Do NOT share the venv/ folders** - They are platform-specific and non-portable
2. **Do NOT commit .env files** - Contains sensitive API keys
3. **Always activate virtual environment** before running
4. **Each practical runs on a different port** - You can run multiple simultaneously
5. **Check firewalls** - Make sure ports 5000-5002 are not blocked

---

## Quick Command Reference

| Action | Linux/Mac | Windows |
|--------|-----------|---------|
| Create venv | `python3 -m venv venv` | `python -m venv venv` |
| Activate | `source venv/bin/activate` | `venv\Scripts\activate` |
| Deactivate | `deactivate` | `deactivate` |
| Install deps | `pip install -r requirements.txt` | Same |
| Run Python | `python3 app.py` | `python app.py` |

---

**Happy Coding! 🚀**
- **GUI**: tkinter, GTK3
- **APIs**: TMDB, Google Generative AI
- **Tools**: Git, pip, pkg-config

---

## Author

Created as part of capstone practical assignments.

## License

Educational use only.
