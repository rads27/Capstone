#!/bin/bash

cd /home/atharva/Work/capstoneradha/practical3

echo "🤖 Starting Gemini Chatbot..."

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found. Running setup..."
    bash setup.sh
fi

# Activate venv and run
source venv/bin/activate
python3 chatbot.py
