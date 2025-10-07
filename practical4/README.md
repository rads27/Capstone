# Countdown Timer - Cross-Platform Application

Professional countdown timer with multiple implementations for different platforms:
- **SFML C++ version** (Recommended) - Cross-platform with modern graphics
- **GTK C++ version** (Linux-only) - Native Linux experience  
- **Qt C++ version** (Windows/Linux/macOS) - Enterprise cross-platform support
- **Flask Web version** - Browser-based, works everywhere

## Features

- ⏱️ Set custom countdown timer (hours, minutes, seconds)
- ▶️ Start, Pause, and Reset controls
- 🚀 Quick preset buttons (1, 5, 10, 30 minutes) - *GTK version only*
- 🔔 Alert notification when timer completes
- 💻 Clean, modern GUI interface with LCD-style display
- 🎨 Dark theme with professional styling

## 🎯 Which Version Should I Use?

| Feature | SFML (Recommended) | GTK | Qt | Flask Web |
|---------|-------------------|-----|----|-----------| 
| **Platform** | Windows, Linux, macOS | Linux only | Windows, Linux, macOS | Browser-based |
| **File** | `countdown_timer_sfml.cpp` | `countdown_timer.cpp` | `countdown_timer_qt.cpp` | `app.py` |
| **Setup Difficulty** | ⭐⭐ Easy | ⭐⭐⭐ Medium | ⭐⭐⭐⭐ Hard | ⭐ Easiest |
| **Compile Time** | Fast | Fast | Slow | No compilation |
| **Dependencies** | SFML | GTK3 | Qt5 | Python+Flask |
| **Modern UI** | ✅ Yes | Basic | ✅ Yes | ✅ Yes |
| **Quick Presets** | ✅ Yes | ✅ Yes | ❌ No | ✅ Yes |
| **Best For** | C++ cross-platform | Linux native | Enterprise apps | Quick demo |

---

## 🎮 SFML Version (RECOMMENDED - Cross-Platform C++)

### Why SFML?
- ✅ Works on Windows, Linux, and macOS
- ✅ Easy to install and compile
- ✅ Modern graphics rendering
- ✅ Lightweight and fast
- ✅ Active development and community

### Requirements

- C++ compiler (g++, MinGW, or MSVC)
- SFML 2.5+ library

### Installation

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install libsfml-dev
```

**Fedora:**
```bash
sudo dnf install SFML-devel
```

**Arch Linux:**
```bash
sudo pacman -S sfml
```

**macOS:**
```bash
brew install sfml
```

**Windows:**
1. Download SFML from https://www.sfml-dev.org/download.php
2. Choose version matching your compiler:
   - MinGW users: Download "GCC MinGW" version
   - Visual Studio users: Download matching VS version
3. Extract to `C:\SFML`
4. Add `C:\SFML\bin` to your PATH environment variable

### Compilation

**Linux/macOS:**
```bash
chmod +x compile_sfml.sh
./compile_sfml.sh
```

**Windows:**
```cmd
compile_sfml.bat
```

**Manual compilation:**
```bash
# Linux/macOS
g++ countdown_timer_sfml.cpp -o countdown_timer_sfml \
    -lsfml-graphics -lsfml-window -lsfml-system -std=c++11

# Windows (MinGW)
g++ countdown_timer_sfml.cpp -o countdown_timer_sfml.exe \
    -IC:\SFML\include -LC:\SFML\lib \
    -lsfml-graphics -lsfml-window -lsfml-system -std=c++11
```

### Running

**Linux/macOS:**
```bash
./countdown_timer_sfml
```

**Windows:**
```cmd
countdown_timer_sfml.exe
```

### Features
- Set hours, minutes, seconds with keyboard input
- Quick preset buttons (1, 5, 10, 30 minutes)
- Start, Pause/Resume, Reset controls
- Modern dark theme UI
- Visual countdown display
- Tab key to switch between input fields
- System beep when timer completes

---

## 🐧 GTK Version (Linux Only)

### Requirements

- C++ compiler (g++)
- GTK+ 3.0 development libraries

### Installation

**Ubuntu/Debian:**
```bash
sudo apt-get install libgtk-3-dev
```

**Fedora:**
```bash
sudo dnf install gtk3-devel
```

**Arch Linux:**
```bash
sudo pacman -S gtk3
```

### Compilation

**Method 1 - Direct compilation:**
```bash
g++ countdown_timer.cpp -o countdown_timer `pkg-config --cflags --libs gtk+-3.0`
```

**Method 2 - Using provided script:**
```bash
chmod +x compile.sh
./compile.sh
```

### Running

**If you encounter "symbol lookup error" (snap conflicts):**
```bash
chmod +x run_timer.sh
./run_timer.sh
```

**Normal execution:**
```bash
./countdown_timer
```

---

## 🌍 Qt Version (Cross-Platform)

### Requirements

- C++ compiler (g++, MSVC, or MinGW)
- Qt5 development libraries
- qmake build tool

### Installation

**Windows:**
1. Download Qt from https://www.qt.io/download-open-source
2. Install Qt 5.15 or later with MinGW or MSVC
3. Add Qt bin directory to PATH (e.g., `C:\Qt\5.15.2\mingw81_64\bin`)

**Ubuntu/Debian:**
```bash
sudo apt-get install qt5-default qtbase5-dev
```

**Fedora:**
```bash
sudo dnf install qt5-qtbase-devel
```

**Arch Linux:**
```bash
sudo pacman -S qt5-base
```

**macOS:**
```bash
brew install qt5
export PATH="/usr/local/opt/qt@5/bin:$PATH"
```

### Compilation

**Linux/macOS:**
```bash
chmod +x compile_qt.sh
./compile_qt.sh
```

**Windows:**
```cmd
compile_qt.bat
```

**Manual compilation (all platforms):**
```bash
# Create project file
qmake -project
# Add Qt configuration
echo "QT += widgets" >> *.pro
echo "CONFIG += c++11" >> *.pro
# Build
qmake
make        # Linux/macOS
nmake       # Windows (Visual Studio)
mingw32-make  # Windows (MinGW)
```

### Running

**Linux/macOS:**
```bash
./countdown_timer_qt
```

**Windows:**
```cmd
countdown_timer_qt.exe
```

Or just double-click the executable!

---

## Usage

1. **Set Time**: Enter hours, minutes, and seconds in the input fields
2. **Quick Presets** (GTK only): Click preset buttons for common durations
3. **Start**: Click the Start button to begin countdown
4. **Pause**: Pause the timer at any time
5. **Reset**: Reset timer to 00:00:00

## Troubleshooting

### Linux - "symbol lookup error" with GTK version

This occurs when snap packages interfere with system libraries. Solution:
```bash
chmod +x run_timer.sh
./run_timer.sh
```

The script bypasses snap library conflicts by using system libraries directly.

### Windows - "qmake not found"

1. Verify Qt installation
2. Add Qt bin directory to PATH:
   - Right-click "This PC" → Properties → Advanced system settings
   - Environment Variables → System Variables → Path → Edit
   - Add: `C:\Qt\5.15.2\mingw81_64\bin` (adjust version as needed)
3. Restart terminal

### macOS - Qt not found

If installed via Homebrew:
```bash
export PATH="/usr/local/opt/qt@5/bin:$PATH"
# Add to ~/.zshrc or ~/.bash_profile to make permanent
```

### Compilation errors

**"gtk/gtk.h: No such file or directory"**
- Install GTK3 development libraries (see Installation section)

**"QtWidgets/QApplication: No such file or directory"**
- Install Qt5 development libraries (see Installation section)
- Verify qmake is in PATH

## Project Structure

```
practical4/
├── countdown_timer.cpp      # GTK version (Linux only)
├── countdown_timer_qt.cpp   # Qt version (cross-platform)
├── compile.sh              # GTK compilation script
├── compile_qt.sh           # Qt compilation (Linux/macOS)
├── compile_qt.bat          # Qt compilation (Windows)
├── run_timer.sh            # GTK wrapper for snap conflicts
└── README.md               # This file
```

## Code Structure

### GTK Version
- `CountdownTimer` struct: Application state and widgets
- GTK3 widgets: `GtkLabel`, `GtkSpinButton`, `GtkButton`
- Timer callback: `g_timeout_add()` for 1-second updates
- Signal handlers: `on_*_clicked()` functions

### Qt Version
- `CountdownTimer` class: Inherits `QWidget`
- Qt widgets: `QLCDNumber`, `QSpinBox`, `QPushButton`
- Timer mechanism: `QTimer` with slots
- Styling: Dark theme with green LCD segments
- Signals/Slots: Modern Qt connection syntax
