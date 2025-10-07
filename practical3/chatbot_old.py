import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, font
import google.generativeai as genai
from dotenv import load_dotenv
import os
from datetime import datetime
import threading
import json
from pathlib import Path

class GeminiChatbot:
    def __init__(self, root):
        self.root = root
        self.root.title("Gemini AI Chatbot")
        self.root.geometry("1200x750")
        self.root.configure(bg='#0f0f0f')
        self.root.minsize(1000, 600)
        
        # History management
        self.history_dir = Path('chat_history')
        self.history_dir.mkdir(exist_ok=True)
        self.current_chat_id = None
        self.chat_sessions = []
        
        # Load API key
        load_dotenv()
        api_key = os.getenv('GEMINI_API_KEY')
        
        if not api_key or api_key == 'your_api_key_here':
            messagebox.showerror("API Key Missing", 
                "Please add your Gemini API key in the .env file!\n\n"
                "Get your key from: https://makersuite.google.com/app/apikey")
            self.root.quit()
            return
        
        # Configure Gemini
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-pro')
        self.chat = self.model.start_chat(history=[])
        
        self.setup_ui()
        
        # Load chat history after UI is ready
        self.load_chat_sessions()
        
        # Load most recent chat or start new
        if self.chat_sessions:
            self.load_chat_session(self.chat_sessions[0]['id'])
        else:
            self.new_chat()
        
    def setup_ui(self):
        # Main container
        main_container = tk.Frame(self.root, bg='#0f0f0f')
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # Left sidebar - Chat History
        sidebar = tk.Frame(main_container, bg='#1a1a1a', width=280)
        sidebar.pack(side=tk.LEFT, fill=tk.Y)
        sidebar.pack_propagate(False)
        
        # Sidebar header
        sidebar_header = tk.Frame(sidebar, bg='#1a1a1a')
        sidebar_header.pack(fill=tk.X, padx=15, pady=(15, 10))
        
        history_title = tk.Label(
            sidebar_header,
            text="💬 Chat History",
            font=('Segoe UI', 13, 'bold'),
            bg='#1a1a1a',
            fg='#e8eaed'
        )
        history_title.pack(anchor=tk.W)
        
        # New chat button
        new_chat_btn = tk.Button(
            sidebar,
            text="+ New Chat",
            command=self.new_chat,
            font=('Segoe UI', 10, 'bold'),
            bg='#8ab4f8',
            fg='#000000',
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor='hand2',
            activebackground='#aecbfa',
            activeforeground='#000000',
            bd=0
        )
        new_chat_btn.pack(fill=tk.X, padx=15, pady=(0, 10))
        
        # Chat history list with scrollbar
        history_frame = tk.Frame(sidebar, bg='#1a1a1a')
        history_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
        
        # Scrollbar for history
        history_scrollbar = tk.Scrollbar(history_frame, bg='#1a1a1a', troughcolor='#1a1a1a')
        history_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.history_listbox = tk.Listbox(
            history_frame,
            font=('Segoe UI', 10),
            bg='#1a1a1a',
            fg='#e8eaed',
            selectbackground='#3c4043',
            selectforeground='#8ab4f8',
            relief=tk.FLAT,
            highlightthickness=0,
            bd=0,
            yscrollcommand=history_scrollbar.set,
            activestyle='none'
        )
        self.history_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        history_scrollbar.config(command=self.history_listbox.yview)
        self.history_listbox.bind('<<ListboxSelect>>', self.on_history_select)
        
        # Right side - Chat area
        chat_container = tk.Frame(main_container, bg='#0f0f0f')
        chat_container.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Header with gradient effect
        header_frame = tk.Frame(chat_container, bg='#1f1f1f', height=70)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        header_content = tk.Frame(header_frame, bg='#1f1f1f')
        header_content.pack(fill=tk.BOTH, expand=True, padx=30, pady=15)
        
        title_label = tk.Label(
            header_content, 
            text="🤖 Gemini AI Assistant", 
            font=('Segoe UI', 18, 'bold'),
            bg='#1f1f1f',
            fg='#8ab4f8'
        )
        title_label.pack(side=tk.LEFT)
        
        subtitle_label = tk.Label(
            header_content,
            text="Powered by Google Gemini",
            font=('Segoe UI', 9),
            bg='#1f1f1f',
            fg='#9aa0a6'
        )
        subtitle_label.pack(side=tk.LEFT, padx=15)
        
        # Chat display area with better styling
        chat_frame = tk.Frame(chat_container, bg='#0f0f0f')
        chat_frame.pack(fill=tk.BOTH, expand=True, padx=25, pady=15)
        
        # Custom scrollbar
        scrollbar = tk.Scrollbar(chat_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.chat_display = tk.Text(
            chat_frame,
            wrap=tk.WORD,
            font=('Segoe UI', 11),
            bg='#1f1f1f',
            fg='#e8eaed',
            insertbackground='#8ab4f8',
            relief=tk.FLAT,
            padx=20,
            pady=20,
            spacing1=5,
            spacing3=12,
            bd=0,
            highlightthickness=0,
            yscrollcommand=scrollbar.set
        )
        self.chat_display.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.chat_display.yview)
        self.chat_display.config(state=tk.DISABLED)
        
        # Configure tags for beautiful message styling
        self.chat_display.tag_config('user_label', foreground='#8ab4f8', font=('Segoe UI', 10, 'bold'))
        self.chat_display.tag_config('bot_label', foreground='#81c995', font=('Segoe UI', 10, 'bold'))
        self.chat_display.tag_config('timestamp', foreground='#5f6368', font=('Segoe UI', 8))
        self.chat_display.tag_config('user_msg', foreground='#e8eaed', font=('Segoe UI', 11), lmargin1=20, lmargin2=20)
        self.chat_display.tag_config('bot_msg', foreground='#e8eaed', font=('Segoe UI', 11), lmargin1=20, lmargin2=20)
        self.chat_display.tag_config('user_bg', background='#1e3a5f', lmargin1=15, lmargin2=15, rmargin=15, spacing1=8, spacing3=8)
        self.chat_display.tag_config('bot_bg', background='#1e3a1f', lmargin1=15, lmargin2=15, rmargin=15, spacing1=8, spacing3=8)
        
        # Input area with modern design
        input_container = tk.Frame(chat_container, bg='#0f0f0f')
        input_container.pack(fill=tk.X, padx=25, pady=(0, 20))
        
        # Input frame with border effect
        input_frame = tk.Frame(input_container, bg='#2a2a2a', highlightbackground='#3c4043', highlightthickness=1)
        input_frame.pack(fill=tk.BOTH, expand=True)
        
        # Inner padding frame
        input_padding = tk.Frame(input_frame, bg='#2a2a2a')
        input_padding.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        # Message input with custom scrollbar
        input_scroll_frame = tk.Frame(input_padding, bg='#2a2a2a')
        input_scroll_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        input_scrollbar = tk.Scrollbar(input_scroll_frame, bg='#2a2a2a', troughcolor='#2a2a2a')
        input_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.message_input = tk.Text(
            input_scroll_frame,
            height=3,
            font=('Segoe UI', 11),
            bg='#2a2a2a',
            fg='#e8eaed',
            insertbackground='#8ab4f8',
            relief=tk.FLAT,
            padx=15,
            pady=12,
            wrap=tk.WORD,
            bd=0,
            highlightthickness=0,
            yscrollcommand=input_scrollbar.set
        )
        self.message_input.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        input_scrollbar.config(command=self.message_input.yview)
        self.message_input.bind('<Return>', self.send_message)
        self.message_input.bind('<Shift-Return>', lambda e: None)
        self.message_input.focus()
        
        # Placeholder text
        self.message_input.insert('1.0', 'Type your message here... (Press Enter to send, Shift+Enter for new line)')
        self.message_input.config(fg='#5f6368')
        self.message_input.bind('<FocusIn>', self.on_input_focus_in)
        self.message_input.bind('<FocusOut>', self.on_input_focus_out)
        
        # Buttons frame
        buttons_frame = tk.Frame(input_padding, bg='#2a2a2a')
        buttons_frame.pack(side=tk.RIGHT, padx=(10, 5))
        
        # Send button with icon
        self.send_button = tk.Button(
            buttons_frame,
            text="Send ➤",
            command=self.send_message,
            font=('Segoe UI', 10, 'bold'),
            bg='#8ab4f8',
            fg='#000000',
            relief=tk.FLAT,
            padx=25,
            pady=10,
            cursor='hand2',
            activebackground='#aecbfa',
            activeforeground='#000000',
            bd=0
        )
        self.send_button.pack(pady=(0, 5))
        
        # Clear button
        clear_button = tk.Button(
            buttons_frame,
            text="Clear",
            command=self.clear_chat,
            font=('Segoe UI', 9),
            bg='#3c4043',
            fg='#e8eaed',
            relief=tk.FLAT,
            padx=25,
            pady=8,
            cursor='hand2',
            activebackground='#5f6368',
            activeforeground='#e8eaed',
            bd=0
        )
        clear_button.pack()
        
        # Status bar with modern look
        status_frame = tk.Frame(chat_container, bg='#1a1a1a', height=30)
        status_frame.pack(fill=tk.X)
        status_frame.pack_propagate(False)
        
        self.status_label = tk.Label(
            status_frame,
            text="● Ready",
            font=('Segoe UI', 9),
            bg='#1a1a1a',
            fg='#81c995',
            anchor=tk.W,
            padx=30
        )
        self.status_label.pack(fill=tk.BOTH, expand=True)
        
    def on_input_focus_in(self, event):
        """Remove placeholder text on focus"""
        if self.message_input.get('1.0', tk.END).strip() == 'Type your message here... (Press Enter to send, Shift+Enter for new line)':
            self.message_input.delete('1.0', tk.END)
            self.message_input.config(fg='#e8eaed')
    
    def on_input_focus_out(self, event):
        """Add placeholder text when empty"""
        if not self.message_input.get('1.0', tk.END).strip():
            self.message_input.insert('1.0', 'Type your message here... (Press Enter to send, Shift+Enter for new line)')
            self.message_input.config(fg='#5f6368')
    
    def send_message(self, event=None):
        # Shift+Enter for newline, Enter to send
        if event and event.state & 0x1:  # Shift key pressed
            return
        
        message = self.message_input.get("1.0", tk.END).strip()
        
        # Check if placeholder
        if not message or message == 'Type your message here... (Press Enter to send, Shift+Enter for new line)':
            return "break"
        
        # Display user message
        self.display_message("You", message, is_user=True)
        self.message_input.delete("1.0", tk.END)
        
        # Disable send button while processing
        self.send_button.config(state=tk.DISABLED, text="Sending...")
        self.status_label.config(text="● Gemini is thinking...", fg='#f9ab00')
        
        # Get response in a separate thread
        thread = threading.Thread(target=self.get_gemini_response, args=(message,))
        thread.daemon = True
        thread.start()
        
        return "break"
    
    def get_gemini_response(self, message):
        try:
            response = self.chat.send_message(message)
            bot_message = response.text
            
            # Update UI from main thread
            self.root.after(0, self.display_message, "Gemini", bot_message, False)
            self.root.after(0, self.status_label.config, {"text": "● Ready", "fg": "#81c995"})
            
            # Save to history
            self.root.after(0, self.save_current_chat)
            
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            self.root.after(0, self.display_message, "System", error_msg, False)
            self.root.after(0, self.status_label.config, {"text": "● Error occurred", "fg": "#f28b82"})
        
        finally:
            self.root.after(0, self.send_button.config, {"state": tk.NORMAL, "text": "Send ➤"})
    
    def display_message(self, sender, message, is_user):
        self.chat_display.config(state=tk.NORMAL)
        
        # Add spacing
        self.chat_display.insert(tk.END, "\n")
        
        # Timestamp
        timestamp = datetime.now().strftime("%H:%M")
        
        # Message with bubble effect
        if is_user:
            # User message (right-aligned, blue bubble)
            self.chat_display.insert(tk.END, f"{sender} ", 'user_label')
            self.chat_display.insert(tk.END, f"• {timestamp}\n", 'timestamp')
            self.chat_display.insert(tk.END, f"{message}\n", ('user_msg', 'user_bg'))
        else:
            # Bot message (left-aligned, green bubble)
            self.chat_display.insert(tk.END, f"{sender} ", 'bot_label')
            self.chat_display.insert(tk.END, f"• {timestamp}\n", 'timestamp')
            self.chat_display.insert(tk.END, f"{message}\n", ('bot_msg', 'bot_bg'))
        
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END)
    
    def clear_chat(self):
        """Clear current chat display"""
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.delete("1.0", tk.END)
        self.chat_display.config(state=tk.DISABLED)
        
        # Restart chat
        self.chat = self.model.start_chat(history=[])
        self.display_message("Gemini", "Chat cleared! How can I help you?", is_user=False)
        self.status_label.config(text="● Chat cleared", fg='#f9ab00')
    
    def new_chat(self):
        """Start a new chat session"""
        # Create new chat ID
        self.current_chat_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Clear display
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.delete("1.0", tk.END)
        self.chat_display.config(state=tk.DISABLED)
        
        # Reset chat
        self.chat = self.model.start_chat(history=[])
        
        # Welcome message
        self.display_message("Gemini", "Hello! I'm Gemini AI. How can I help you today?", is_user=False)
        
        # Update history list
        self.update_history_list()
        self.status_label.config(text="● New chat started", fg='#81c995')
    
    def load_chat_sessions(self):
        """Load all chat sessions from history folder"""
        self.chat_sessions = []
        
        for file_path in sorted(self.history_dir.glob('*.json'), reverse=True):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    chat_data = json.load(f)
                    self.chat_sessions.append(chat_data)
            except Exception as e:
                print(f"Error loading {file_path}: {e}")
        
        self.update_history_list()
    
    def update_history_list(self):
        """Update the history listbox"""
        self.history_listbox.delete(0, tk.END)
        
        for session in self.chat_sessions:
            # Get first message or use default
            title = session.get('title', 'New Chat')
            date = session.get('date', '')
            
            display_text = f"  {title[:35]}..."
            if len(title) <= 35:
                display_text = f"  {title}"
            
            self.history_listbox.insert(tk.END, display_text)
    
    def on_history_select(self, event):
        """Handle history selection"""
        selection = self.history_listbox.curselection()
        if selection:
            index = selection[0]
            if index < len(self.chat_sessions):
                chat_id = self.chat_sessions[index]['id']
                self.load_chat_session(chat_id)
    
    def load_chat_session(self, chat_id):
        """Load a specific chat session"""
        chat_file = self.history_dir / f"{chat_id}.json"
        
        if not chat_file.exists():
            return
        
        try:
            with open(chat_file, 'r', encoding='utf-8') as f:
                chat_data = json.load(f)
            
            self.current_chat_id = chat_id
            
            # Clear display
            self.chat_display.config(state=tk.NORMAL)
            self.chat_display.delete("1.0", tk.END)
            self.chat_display.config(state=tk.DISABLED)
            
            # Restore messages
            for msg in chat_data.get('messages', []):
                self.display_message(
                    msg['sender'],
                    msg['content'],
                    is_user=(msg['sender'] == 'You')
                )
            
            # Reset chat model (can't restore exact history, but display is restored)
            self.chat = self.model.start_chat(history=[])
            
            self.status_label.config(text=f"● Loaded chat from {chat_data.get('date', '')}", fg='#81c995')
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load chat: {e}")
    
    def save_current_chat(self):
        """Save current chat to history"""
        if not self.current_chat_id:
            self.current_chat_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Extract messages from display
        messages = []
        content = self.chat_display.get("1.0", tk.END)
        
        # Parse messages (simple extraction)
        lines = content.split('\n')
        current_msg = None
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            if line.startswith('You ') or line.startswith('Gemini '):
                if current_msg:
                    messages.append(current_msg)
                
                sender = line.split('•')[0].strip()
                current_msg = {'sender': sender, 'content': ''}
            elif current_msg:
                current_msg['content'] += line + '\n'
        
        if current_msg:
            messages.append(current_msg)
        
        # Clean up message content
        for msg in messages:
            msg['content'] = msg['content'].strip()
        
        # Get title from first user message
        title = "New Chat"
        for msg in messages:
            if msg['sender'] == 'You' and msg['content']:
                title = msg['content'][:50]
                break
        
        # Save to file
        chat_data = {
            'id': self.current_chat_id,
            'title': title,
            'date': datetime.now().strftime("%Y-%m-%d %H:%M"),
            'messages': messages
        }
        
        chat_file = self.history_dir / f"{self.current_chat_id}.json"
        
        try:
            with open(chat_file, 'w', encoding='utf-8') as f:
                json.dump(chat_data, f, indent=2, ensure_ascii=False)
            
            # Reload sessions and update list
            self.load_chat_sessions()
            
        except Exception as e:
            print(f"Error saving chat: {e}")

def main():
    root = tk.Tk()
    app = GeminiChatbot(root)
    root.mainloop()

if __name__ == "__main__":
    main()
