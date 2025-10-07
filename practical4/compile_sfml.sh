#!/bin/bash

echo "=========================================="
echo "  Countdown Timer - SFML Compilation"
echo "=========================================="
echo ""

# Check if SFML is installed
if ! pkg-config --exists sfml-all; then
    echo "❌ SFML not found!"
    echo ""
    echo "Please install SFML first:"
    echo ""
    echo "Ubuntu/Debian:"
    echo "  sudo apt-get update"
    echo "  sudo apt-get install libsfml-dev"
    echo ""
    echo "Fedora:"
    echo "  sudo dnf install SFML-devel"
    echo ""
    echo "Arch Linux:"
    echo "  sudo pacman -S sfml"
    echo ""
    exit 1
fi

echo "✓ SFML found"
echo ""
echo "Compiling countdown_timer_sfml.cpp..."

g++ countdown_timer_sfml.cpp -o countdown_timer_sfml \
    -lsfml-graphics -lsfml-window -lsfml-system \
    -std=c++11

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Compilation successful!"
    echo ""
    echo "Run the timer with:"
    echo "  ./countdown_timer_sfml"
    echo ""
else
    echo ""
    echo "❌ Compilation failed!"
    exit 1
fi
