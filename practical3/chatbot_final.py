import tkinter as tk
from tkinter import ttk, messagebox, Frame, Label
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
                "Please add your API key in the .env file!")
            self.root.quit()
            return
        
        # Configure AI
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
        self.chat = self.model.start_chat(history=[])
        
        self.setup_ui()
        
        # Load chat history
        self.load_chat_sessions()
        
        if self.chat_sessions:
            self.load_chat_session(self.chat_sessions[0]['id'])
        else:
            self.new_chat()
    
    def setup_ui(self):
        # Main container
        main_container = tk.Frame(self.root, bg='#1e1e1e')
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # Left sidebar
        sidebar = tk.Frame(main_container, bg='#252526', width=280)
        sidebar.pack(side=tk.LEFT, fill=tk.Y)
        sidebar.pack_propagate(False)
        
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
            bd=0
        )
        new_chat_btn.pack(fill=tk.X)
        
        def on_enter(e): new_chat_btn.config(bg='#1177bb')
        def on_leave(e): new_chat_btn.config(bg='#0e639c')
        new_chat_btn.bind('<Enter>', on_enter)
        new_chat_btn.bind('<Leave>', on_leave)
        
        # History list
        history_container = tk.Frame(sidebar, bg='#252526')
        history_container.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 15))
        
        scrollbar = tk.Scrollbar(history_container)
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
            yscrollcommand=scrollbar.set
        )
        self.history_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.history_listbox.bind('<<ListboxSelect>>', self.on_history_select)
        scrollbar.config(command=self.history_listbox.yview)
        
        # Right side - Chat area
        chat_container = tk.Frame(main_container, bg='#1e1e1e')
        chat_container.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Header
        header_frame = tk.Frame(chat_container, bg='#2d2d30', height=65)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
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
        
        # INPUT AREA FIRST (at bottom)
        input_outer = tk.Frame(chat_container, bg='#2d2d30')
        input_outer.pack(side=tk.BOTTOM, fill=tk.X)
        
        tk.Frame(input_outer, bg='#3e3e42', height=1).pack(fill=tk.X)
        
        input_inner = tk.Frame(input_outer, bg='#2d2d30')
        input_inner.pack(fill=tk.X, padx=20, pady=15)
        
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
        
        self.placeholder_text = "Type a message..."
        self.has_placeholder = True
        self.message_input.insert('1.0', self.placeholder_text)
        self.message_input.config(fg='#6a6a6a')
        
        self.message_input.bind('<FocusIn>', self.on_input_focus_in)
        self.message_input.bind('<FocusOut>', self.on_input_focus_out)
        self.message_input.bind('<Key>', self.on_key_press)
        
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
            bd=0
        )
        self.send_button.pack(side=tk.RIGHT)
        
        def send_enter(e): self.send_button.config(bg='#1177bb')
        def send_leave(e): self.send_button.config(bg='#0e639c')
        self.send_button.bind('<Enter>', send_enter)
        self.send_button.bind('<Leave>', send_leave)
        
        # CHAT DISPLAY with Canvas for real bubbles
        chat_frame = tk.Frame(chat_container, bg='#1e1e1e')
        chat_frame.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(chat_frame, bg='#1e1e1e')
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.chat_canvas = tk.Canvas(
            chat_frame,
            bg='#1e1e1e',
            highlightthickness=0,
            yscrollcommand=scrollbar.set
        )
        self.chat_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.chat_canvas.yview)
        
        self.chat_inner_frame = tk.Frame(self.chat_canvas, bg='#1e1e1e')
        self.chat_canvas_window = self.chat_canvas.create_window((0, 0), window=self.chat_inner_frame, anchor='nw')
        
        self.chat_inner_frame.bind('<Configure>', lambda e: self.chat_canvas.configure(scrollregion=self.chat_canvas.bbox('all')))
        self.chat_canvas.bind('<Configure>', self._on_canvas_configure)
        
        self.root.after(100, self.message_input.focus)
    
    def _on_canvas_configure(self, event):
        self.chat_canvas.itemconfig(self.chat_canvas_window, width=event.width)
    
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
        
        if not message or self.has_placeholder:
            return "break"
        
        self.display_message("You", message, is_user=True)
        self.message_input.delete("1.0", tk.END)
        self.has_placeholder = False
        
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
        # Create message bubble container
        bubble_container = tk.Frame(self.chat_inner_frame, bg='#1e1e1e')
        bubble_container.pack(fill=tk.X, padx=20, pady=10)
        
        timestamp = datetime.now().strftime("%H:%M")
        
        if is_user:
            # User message - right aligned
            label_frame = tk.Frame(bubble_container, bg='#1e1e1e')
            label_frame.pack(side=tk.RIGHT)
            
            time_label = tk.Label(
                label_frame,
                text=f"You • {timestamp}",
                font=('Segoe UI', 9),
                bg='#1e1e1e',
                fg='#9cdcfe'
            )
            time_label.pack(anchor='e')
            
            bubble = tk.Label(
                bubble_container,
                text=message,
                font=('Segoe UI', 11),
                bg='#0e639c',
                fg='#ffffff',
                padx=15,
                pady=10,
                wraplength=500,
                justify='left',
                anchor='w'
            )
            bubble.pack(side=tk.RIGHT, anchor='e')
        else:
            # AI message - left aligned
            label_frame = tk.Frame(bubble_container, bg='#1e1e1e')
            label_frame.pack(side=tk.LEFT)
            
            time_label = tk.Label(
                label_frame,
                text=f"AI • {timestamp}",
                font=('Segoe UI', 9),
                bg='#1e1e1e',
                fg='#4ec9b0'
            )
            time_label.pack(anchor='w')
            
            bubble = tk.Label(
                bubble_container,
                text=message,
                font=('Segoe UI', 11),
                bg='#2d2d30',
                fg='#d4d4d4',
                padx=15,
                pady=10,
                wraplength=500,
                justify='left',
                anchor='w'
            )
            bubble.pack(side=tk.LEFT, anchor='w')
        
        self.chat_canvas.update_idletasks()
        self.chat_canvas.yview_moveto(1.0)
    
    def clear_chat(self):
        for widget in self.chat_inner_frame.winfo_children():
            widget.destroy()
        
        self.chat = self.model.start_chat(history=[])
        self.display_message("AI", "Hello! How can I assist you today?", is_user=False)
    
    def new_chat(self):
        self.current_chat_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        for widget in self.chat_inner_frame.winfo_children():
            widget.destroy()
        
        self.chat = self.model.start_chat(history=[])
        self.display_message("AI", "Hello! I'm your AI assistant. How can I help you today?", is_user=False)
        
        self.update_history_list()
    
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
            
            for widget in self.chat_inner_frame.winfo_children():
                widget.destroy()
            
            for msg in chat_data.get('messages', []):
                self.display_message(
                    msg['sender'],
                    msg['content'],
                    is_user=(msg['sender'] == 'You')
                )
            
            self.chat = self.model.start_chat(history=[])
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load chat: {e}")
    
    def save_current_chat(self):
        if not self.current_chat_id:
            self.current_chat_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        messages = []
        
        for widget in self.chat_inner_frame.winfo_children():
            # Extract messages from bubble containers
            labels = [w for w in widget.winfo_children() if isinstance(w, tk.Label)]
            for label in labels:
                text = label.cget('text')
                if '•' in text:
                    sender = text.split('•')[0].strip()
                else:
                    messages.append({'sender': sender, 'content': text})
        
        if messages:
            title = messages[0]['content'][:50] if messages else "New Chat"
            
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
