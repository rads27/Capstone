#!/bin/bash

echo "🤖 Setting up Gemini Chatbot..."

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -q --upgrade pip
pip install -q -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "⚠️  IMPORTANT: Edit the .env file and add your Gemini API key!"
echo "   Get your key from: https://makersuite.google.com/app/apikey"
echo ""
echo "To run the chatbot:"
echo "   source venv/bin/activate"
echo "   python chatbot.py"
echo ""
