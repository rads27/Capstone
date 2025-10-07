# Gemini Chatbot - Practical 3

A modern GUI chatbot application using Google's Gemini AI API.

## Features

- 🤖 **Gemini AI Integration** - Powered by Google's Gemini Pro model
- 💬 **Real-time Chat** - Threaded responses for smooth UI
- 🎨 **Modern Dark UI** - Clean, professional interface
- 📝 **Chat History** - Maintains conversation context
- ⌨️ **Keyboard Shortcuts** - Enter to send, Shift+Enter for newline
- 🔄 **Clear Chat** - Reset conversation anytime
- ⏰ **Timestamps** - Shows message time for each message

## Setup

### 1. Get Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Get API Key"
4. Copy your API key

### 2. Install Dependencies

```bash
cd practical3
python3 -m venv venv
source venv/bin/activate  # On Linux/Mac
pip install -r requirements.txt
```

### 3. Configure API Key

Edit the `.env` file and add your API key:

```
GEMINI_API_KEY=your_actual_api_key_here
```

### 4. Run the Chatbot

```bash
python chatbot.py
```

## Usage

1. Type your message in the input box
2. Press **Enter** to send (or click "Send" button)
3. Press **Shift+Enter** to add a new line
4. Click **Clear Chat** to reset conversation
5. Chat history is maintained for context

## UI Features

- **Blue text** - Your messages
- **Green text** - Gemini's responses
- **Gray text** - Timestamps
- **Dark theme** - Easy on the eyes

## Troubleshooting

### API Key Error
If you see "API Key Missing" error:
1. Make sure `.env` file exists in practical3 folder
2. Replace `your_api_key_here` with your actual API key
3. Don't add quotes around the key

### Import Error
If you get module errors:
```bash
pip install google-generativeai python-dotenv
```

### Network Error
- Check your internet connection
- Verify API key is valid
- Check if Gemini API is available in your region

## Example Conversations

Try asking:
- "Explain quantum physics in simple terms"
- "Write a Python function to sort a list"
- "What's the weather like?" (Note: Gemini doesn't have real-time data)
- "Tell me a joke"
- "Help me debug this code: [paste code]"

## Notes

- Gemini Pro is a text-only model
- Conversations are NOT saved after closing
- API calls may have rate limits on free tier
- Internet connection required

## Requirements

- Python 3.8+
- Tkinter (usually comes with Python)
- Internet connection
- Valid Gemini API key

Enjoy chatting with Gemini! 🚀
