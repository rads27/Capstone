#!/bin/bash

echo "🔨 Compiling Countdown Timer..."

# Check if GTK3 is installed
if ! pkg-config --exists gtk+-3.0; then
    echo "❌ Error: GTK+ 3.0 not found!"
    echo "Please install it with: sudo apt-get install libgtk-3-dev"
    exit 1
fi

# Compile
g++ countdown_timer.cpp -o countdown_timer `pkg-config --cflags --libs gtk+-3.0`

if [ $? -eq 0 ]; then
    echo "✅ Compilation successful!"
    echo "Run with: ./countdown_timer"
else
    echo "❌ Compilation failed!"
    exit 1
fi
