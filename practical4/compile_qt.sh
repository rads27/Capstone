#!/bin/bash
# Cross-platform Qt compilation script

echo "Compiling Qt version of Countdown Timer..."

# Check if Qt is installed
if ! command -v qmake &> /dev/null; then
    echo "Error: Qt is not installed!"
    echo ""
    echo "To install Qt on Ubuntu/Debian:"
    echo "  sudo apt install qt5-default qtbase5-dev"
    echo ""
    echo "To install Qt on other platforms:"
    echo "  Download from https://www.qt.io/download"
    exit 1
fi

# Create .pro file for Qt
cat > countdown_timer_qt.pro << 'EOF'
QT += core gui widgets
CONFIG += c++11
TARGET = countdown_timer_qt
TEMPLATE = app
SOURCES += countdown_timer_qt.cpp
EOF

# Run qmake and make
qmake countdown_timer_qt.pro
make

if [ $? -eq 0 ]; then
    echo ""
    echo "✓ Compilation successful!"
    echo "Run with: ./countdown_timer_qt"
else
    echo ""
    echo "✗ Compilation failed!"
    exit 1
fi
