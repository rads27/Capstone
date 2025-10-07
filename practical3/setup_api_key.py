#!/usr/bin/env python3
"""
Quick setup helper for Gemini API key
"""

def main():
    print("=" * 60)
    print("🤖 Gemini Chatbot - API Key Setup")
    print("=" * 60)
    print()
    print("Steps to get your API key:")
    print("1. Go to: https://makersuite.google.com/app/apikey")
    print("2. Sign in with your Google account")
    print("3. Click 'Create API Key' or 'Get API Key'")
    print("4. Copy the generated key")
    print()
    
    api_key = input("Paste your Gemini API key here: ").strip()
    
    if not api_key:
        print("❌ No API key entered. Exiting...")
        return
    
    # Save to .env file
    with open('.env', 'w') as f:
        f.write(f"# Gemini API Key\n")
        f.write(f"GEMINI_API_KEY={api_key}\n")
    
    print()
    print("✅ API key saved to .env file!")
    print()
    print("You can now run the chatbot:")
    print("   bash run.sh")
    print()
    print("Or manually:")
    print("   source venv/bin/activate")
    print("   python chatbot.py")
    print()

if __name__ == "__main__":
    main()
