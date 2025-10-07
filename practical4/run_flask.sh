#!/bin/bash

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install requirements
echo "Installing dependencies..."
pip install -q -r requirements.txt

# Run the Flask app
echo ""
echo "🕐 Starting Countdown Timer..."
echo "🌐 Open http://localhost:5002 in your browser"
echo ""
python3 app.py
