import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, font
import google.generativeai as genai
from dotenv import load_dotenv
import os
from datetime import datetime
import threading
import json
from pathlib import Path

class ModernChatbot:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Assistant")
        self.root.geometry("1200x800")
        self.root.configure(bg='#1e1e1e')
        self.root.minsize(900, 600)
        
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
                "Please add your API key in the .env file!\n\n"
                "Get your key from: https://makersuite.google.com/app/apikey")
            self.root.quit()
            return
        
        # Configure AI
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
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
        main_container = tk.Frame(self.root, bg='#1e1e1e')
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # Left sidebar - Chat History
        sidebar = tk.Frame(main_container, bg='#252526', width=280)
        sidebar.pack(side=tk.LEFT, fill=tk.Y)
        sidebar.pack_propagate(False)
        
        # Sidebar border
        tk.Frame(sidebar, bg='#3e3e42', width=1).pack(side=tk.RIGHT, fill=tk.Y)
        
        # Sidebar header
        sidebar_header = tk.Frame(sidebar, bg='#252526', height=70)
        sidebar_header.pack(fill=tk.X)
        sidebar_header.pack_propagate(False)
        
        header_content = tk.Frame(sidebar_header, bg='#252526')
        header_content.pack(expand=True, pady=15)
        
        history_title = tk.Label(
            header_content,
            text="💬 Conversations",
            font=('Segoe UI', 14, 'bold'),
            bg='#252526',
            fg='#cccccc'
        )
        history_title.pack(anchor=tk.W, padx=20)
        
        # New chat button
        new_chat_frame = tk.Frame(sidebar, bg='#252526')
        new_chat_frame.pack(fill=tk.X, padx=15, pady=(0, 15))
        
        new_chat_btn = tk.Button(
            new_chat_frame,
            text="+ New Chat",
            command=self.new_chat,
            font=('Segoe UI', 11),
            bg='#0e639c',
            fg='#ffffff',
            relief=tk.FLAT,
            padx=25,
            pady=10,
            cursor='hand2',
            activebackground='#1177bb',
            activeforeground='#ffffff',
            bd=0
        )
        new_chat_btn.pack(fill=tk.X)
        
        def on_enter(e):
            new_chat_btn.config(bg='#1177bb')
        def on_leave(e):
            new_chat_btn.config(bg='#0e639c')
        new_chat_btn.bind('<Enter>', on_enter)
        new_chat_btn.bind('<Leave>', on_leave)
        
        # Chat history list
        history_container = tk.Frame(sidebar, bg='#252526')
        history_container.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 15))
        
        scrollbar = tk.Scrollbar(history_container, bg='#252526', troughcolor='#252526')
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.history_listbox = tk.Listbox(
            history_container,
            font=('Segoe UI', 10),
            bg='#252526',
            fg='#cccccc',
            selectbackground='#37373d',
            selectforeground='#ffffff',
            relief=tk.FLAT,
            highlightthickness=0,
            bd=0,
            activestyle='none',
            yscrollcommand=scrollbar.set
        )
        self.history_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.history_listbox.bind('<<ListboxSelect>>', self.on_history_select)
        scrollbar.config(command=self.history_listbox.yview)
        
        # Right side - Chat area
        chat_container = tk.Frame(main_container, bg='#1e1e1e')
        chat_container.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Header bar
        header_frame = tk.Frame(chat_container, bg='#2d2d30', height=65)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        # Bottom border
        tk.Frame(header_frame, bg='#3e3e42', height=1).pack(side=tk.BOTTOM, fill=tk.X)
        
        header_content = tk.Frame(header_frame, bg='#2d2d30')
        header_content.pack(fill=tk.BOTH, expand=True, padx=30, pady=15)
        
        title_label = tk.Label(
            header_content, 
            text="🤖 AI Assistant", 
            font=('Segoe UI', 18, 'bold'),
            bg='#2d2d30',
            fg='#ffffff'
        )
        title_label.pack(side=tk.LEFT)
        
        self.status_indicator = tk.Label(
            header_content,
            text="● Online",
            font=('Segoe UI', 10),
            bg='#2d2d30',
            fg='#4ec9b0'
        )
        self.status_indicator.pack(side=tk.RIGHT)
        
        # Chat display area
        chat_frame = tk.Frame(chat_container, bg='#1e1e1e')
        chat_frame.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)
        
        scrollbar = tk.Scrollbar(chat_frame, bg='#1e1e1e', troughcolor='#1e1e1e')
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.chat_display = tk.Text(
            chat_frame,
            wrap=tk.WORD,
            font=('Segoe UI', 11),
            bg='#1e1e1e',
            fg='#d4d4d4',
            insertbackground='#0e639c',
            relief=tk.FLAT,
            padx=30,
            pady=20,
            spacing1=5,
            spacing3=15,
            bd=0,
            highlightthickness=0,
            yscrollcommand=scrollbar.set
        )
        self.chat_display.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.chat_display.yview)
        self.chat_display.config(state=tk.DISABLED)
        
        # Configure message bubble tags
        self.chat_display.tag_config('user_label', foreground='#9cdcfe', font=('Segoe UI', 9, 'bold'))
        self.chat_display.tag_config('bot_label', foreground='#4ec9b0', font=('Segoe UI', 9, 'bold'))
        self.chat_display.tag_config('timestamp', foreground='#6a6a6a', font=('Segoe UI', 8))
        
        # User messages - blue bubbles on right
        self.chat_display.tag_config('user_msg', 
                                     foreground='#ffffff', 
                                     font=('Segoe UI', 11), 
                                     background='#0e639c',
                                     lmargin1=150,
                                     lmargin2=150,
                                     rmargin=20,
                                     spacing1=8,
                                     spacing3=8)
        
        # AI messages - dark gray bubbles on left
        self.chat_display.tag_config('bot_msg', 
                                     foreground='#d4d4d4', 
                                     font=('Segoe UI', 11),
                                     background='#2d2d30',
                                     lmargin1=20,
                                     lmargin2=20,
                                     rmargin=150,
                                     spacing1=8,
                                     spacing3=8)
        
        # INPUT AREA AT BOTTOM - THIS WILL BE VISIBLE
        input_outer = tk.Frame(chat_container, bg='#2d2d30')
        input_outer.pack(side=tk.BOTTOM, fill=tk.X, padx=0, pady=0)
        
        # Top border
        tk.Frame(input_outer, bg='#3e3e42', height=1).pack(fill=tk.X)
        
        # Inner padding
        input_inner = tk.Frame(input_outer, bg='#2d2d30')
        input_inner.pack(fill=tk.X, padx=20, pady=15)
        
        # Input field container
        input_container = tk.Frame(input_inner, bg='#3c3c3c', highlightbackground='#555555', highlightthickness=1)
        input_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15))
        
        self.message_input = tk.Text(
            input_container,
            height=2,
            font=('Segoe UI', 12),
            bg='#3c3c3c',
            fg='#d4d4d4',
            insertbackground='#0e639c',
            insertwidth=2,
            relief=tk.FLAT,
            padx=15,
            pady=12,
            wrap=tk.WORD,
            bd=0,
            highlightthickness=0
        )
        self.message_input.pack(fill=tk.BOTH, expand=True)
        
        self.message_input.bind('<Return>', self.send_message)
        self.message_input.bind('<Shift-Return>', lambda e: None)
        
        # Placeholder
        self.placeholder_text = "Type a message..."
        self.has_placeholder = False
        
        self.message_input.bind('<FocusIn>', self.on_input_focus_in)
        self.message_input.bind('<FocusOut>', self.on_input_focus_out)
        self.message_input.bind('<Key>', self.on_key_press)
        
        # Show placeholder initially
        self.message_input.insert('1.0', self.placeholder_text)
        self.message_input.config(fg='#6a6a6a')
        self.has_placeholder = True
        
        # Focus the input
        self.message_input.focus()
        
        # Send button
        self.send_button = tk.Button(
            input_inner,
            text="➤",
            command=self.send_message,
            font=('Segoe UI', 16, 'bold'),
            bg='#0e639c',
            fg='#ffffff',
            relief=tk.FLAT,
            width=3,
            height=1,
            cursor='hand2',
            activebackground='#1177bb',
            activeforeground='#ffffff',
            bd=0
        )
        self.send_button.pack(side=tk.RIGHT)
        
        def send_enter(e):
            self.send_button.config(bg='#1177bb')
        def send_leave(e):
            self.send_button.config(bg='#0e639c')
        self.send_button.bind('<Enter>', send_enter)
        self.send_button.bind('<Leave>', send_leave)
    
    def on_key_press(self, event):
        if self.has_placeholder:
            self.message_input.delete('1.0', tk.END)
            self.message_input.config(fg='#d4d4d4')
            self.has_placeholder = False
    
    def on_input_focus_in(self, event):
        if self.has_placeholder:
            self.message_input.delete('1.0', tk.END)
            self.message_input.config(fg='#d4d4d4')
            self.has_placeholder = False
    
    def on_input_focus_out(self, event):
        if not self.message_input.get('1.0', tk.END).strip():
            self.message_input.insert('1.0', self.placeholder_text)
            self.message_input.config(fg='#6a6a6a')
            self.has_placeholder = True
    
    def send_message(self, event=None):
        if event and event.state & 0x1:
            return
        
        message = self.message_input.get("1.0", tk.END).strip()
        
        if not message or message == self.placeholder_text or self.has_placeholder:
            return "break"
        
        self.display_message("You", message, is_user=True)
        self.message_input.delete("1.0", tk.END)
        
        self.send_button.config(state=tk.DISABLED, text="⏳")
        self.status_indicator.config(text="● Thinking", fg='#ce9178')
        
        thread = threading.Thread(target=self.get_ai_response, args=(message,))
        thread.daemon = True
        thread.start()
        
        return "break"
    
    def get_ai_response(self, message):
        try:
            response = self.chat.send_message(message)
            bot_message = response.text
            
            self.root.after(0, self.display_message, "AI", bot_message, False)
            self.root.after(0, self.status_indicator.config, {"text": "● Online", "fg": "#4ec9b0"})
            self.root.after(0, self.save_current_chat)
            
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            self.root.after(0, self.display_message, "System", error_msg, False)
            self.root.after(0, self.status_indicator.config, {"text": "● Error", "fg": "#f48771"})
        
        finally:
            self.root.after(0, self.send_button.config, {"state": tk.NORMAL, "text": "➤"})
    
    def display_message(self, sender, message, is_user):
        self.chat_display.config(state=tk.NORMAL)
        
        self.chat_display.insert(tk.END, "\n\n")
        
        timestamp = datetime.now().strftime("%H:%M")
        
        if is_user:
            self.chat_display.insert(tk.END, f"You ", 'user_label')
            self.chat_display.insert(tk.END, f"• {timestamp}\n", 'timestamp')
            self.chat_display.insert(tk.END, f"{message}\n", 'user_msg')
        else:
            self.chat_display.insert(tk.END, f"AI ", 'bot_label')
            self.chat_display.insert(tk.END, f"• {timestamp}\n", 'timestamp')
            self.chat_display.insert(tk.END, f"{message}\n", 'bot_msg')
        
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END)
    
    def clear_chat(self):
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.delete("1.0", tk.END)
        self.chat_display.config(state=tk.DISABLED)
        
        self.chat = self.model.start_chat(history=[])
        self.display_message("AI", "Hello! How can I assist you today?", is_user=False)
        self.status_indicator.config(text="● Online", fg='#4ec9b0')
    
    def new_chat(self):
        self.current_chat_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.delete("1.0", tk.END)
        self.chat_display.config(state=tk.DISABLED)
        
        self.chat = self.model.start_chat(history=[])
        self.display_message("AI", "Hello! I'm your AI assistant. How can I help you today?", is_user=False)
        
        self.update_history_list()
        self.status_indicator.config(text="● Online", fg='#4ec9b0')
    
    def load_chat_sessions(self):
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
        self.history_listbox.delete(0, tk.END)
        
        for session in self.chat_sessions:
            title = session.get('title', 'New Chat')
            
            display_text = f"  {title[:45]}..."
            if len(title) <= 45:
                display_text = f"  {title}"
            
            self.history_listbox.insert(tk.END, display_text)
    
    def on_history_select(self, event):
        selection = self.history_listbox.curselection()
        if selection:
            index = selection[0]
            if index < len(self.chat_sessions):
                chat_id = self.chat_sessions[index]['id']
                self.load_chat_session(chat_id)
    
    def load_chat_session(self, chat_id):
        chat_file = self.history_dir / f"{chat_id}.json"
        
        if not chat_file.exists():
            return
        
        try:
            with open(chat_file, 'r', encoding='utf-8') as f:
                chat_data = json.load(f)
            
            self.current_chat_id = chat_id
            
            self.chat_display.config(state=tk.NORMAL)
            self.chat_display.delete("1.0", tk.END)
            self.chat_display.config(state=tk.DISABLED)
            
            for msg in chat_data.get('messages', []):
                self.display_message(
                    msg['sender'],
                    msg['content'],
                    is_user=(msg['sender'] == 'You')
                )
            
            self.chat = self.model.start_chat(history=[])
            
            self.status_indicator.config(text=f"● Loaded", fg='#4ec9b0')
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load chat: {e}")
    
    def save_current_chat(self):
        if not self.current_chat_id:
            self.current_chat_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        messages = []
        content = self.chat_display.get("1.0", tk.END)
        
        lines = content.split('\n')
        current_msg = None
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            if line.startswith('You ') or line.startswith('AI '):
                if current_msg:
                    messages.append(current_msg)
                
                sender = line.split('•')[0].strip()
                current_msg = {'sender': sender, 'content': ''}
            elif current_msg:
                current_msg['content'] += line + '\n'
        
        if current_msg:
            messages.append(current_msg)
        
        for msg in messages:
            msg['content'] = msg['content'].strip()
        
        title = "New Chat"
        for msg in messages:
            if msg['sender'] == 'You' and msg['content']:
                title = msg['content'][:50]
                break
        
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
            
            self.load_chat_sessions()
            
        except Exception as e:
            print(f"Error saving chat: {e}")

def main():
    root = tk.Tk()
    app = ModernChatbot(root)
    root.mainloop()

if __name__ == "__main__":
    main()
