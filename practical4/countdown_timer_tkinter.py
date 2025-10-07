import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta
import threading
import time

class CountdownTimer:
    def __init__(self, root):
        self.root = root
        self.root.title("⏱️ Countdown Timer")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        # Timer state
        self.running = False
        self.paused = False
        self.remaining_seconds = 0
        self.end_time = None
        self.timer_thread = None
        
        # Colors
        self.bg_color = "#2b2b2b"
        self.fg_color = "#ffffff"
        self.display_bg = "#1a1a2e"
        self.display_fg = "#00ff88"
        self.button_start = "#4CAF50"
        self.button_pause = "#FF9800"
        self.button_reset = "#2196F3"
        
        self.setup_ui()
    
    def setup_ui(self):
        self.root.configure(bg=self.bg_color)
        
        # Title
        title_frame = tk.Frame(self.root, bg=self.bg_color)
        title_frame.pack(pady=20)
        
        title = tk.Label(title_frame, text="⏱️ COUNTDOWN TIMER", 
                        font=("Arial", 24, "bold"),
                        bg=self.bg_color, fg=self.fg_color)
        title.pack()
        
        # Timer Display
        display_frame = tk.Frame(self.root, bg=self.display_bg, 
                                relief=tk.SUNKEN, bd=5)
        display_frame.pack(pady=20, padx=40, fill=tk.BOTH)
        
        self.time_label = tk.Label(display_frame, text="00:00:00",
                                   font=("Courier New", 72, "bold"),
                                   bg=self.display_bg, fg=self.display_fg)
        self.time_label.pack(pady=30)
        
        # Time labels
        labels_frame = tk.Frame(display_frame, bg=self.display_bg)
        labels_frame.pack(pady=(0, 20))
        
        tk.Label(labels_frame, text="HOURS        MINUTES      SECONDS",
                font=("Arial", 10), bg=self.display_bg, 
                fg="#88ccff").pack()
        
        # Input Frame
        input_frame = tk.Frame(self.root, bg=self.bg_color)
        input_frame.pack(pady=20)
        
        tk.Label(input_frame, text="Set Time:", font=("Arial", 12, "bold"),
                bg=self.bg_color, fg=self.fg_color).pack(side=tk.LEFT, padx=10)
        
        # Hours
        tk.Label(input_frame, text="H:", font=("Arial", 11),
                bg=self.bg_color, fg=self.fg_color).pack(side=tk.LEFT)
        self.hours_var = tk.StringVar(value="0")
        self.hours_spin = tk.Spinbox(input_frame, from_=0, to=23, 
                                     textvariable=self.hours_var,
                                     width=5, font=("Arial", 14),
                                     justify=tk.CENTER)
        self.hours_spin.pack(side=tk.LEFT, padx=5)
        
        # Minutes
        tk.Label(input_frame, text="M:", font=("Arial", 11),
                bg=self.bg_color, fg=self.fg_color).pack(side=tk.LEFT, padx=(10,0))
        self.minutes_var = tk.StringVar(value="0")
        self.minutes_spin = tk.Spinbox(input_frame, from_=0, to=59,
                                       textvariable=self.minutes_var,
                                       width=5, font=("Arial", 14),
                                       justify=tk.CENTER)
        self.minutes_spin.pack(side=tk.LEFT, padx=5)
        
        # Seconds
        tk.Label(input_frame, text="S:", font=("Arial", 11),
                bg=self.bg_color, fg=self.fg_color).pack(side=tk.LEFT, padx=(10,0))
        self.seconds_var = tk.StringVar(value="0")
        self.seconds_spin = tk.Spinbox(input_frame, from_=0, to=59,
                                       textvariable=self.seconds_var,
                                       width=5, font=("Arial", 14),
                                       justify=tk.CENTER)
        self.seconds_spin.pack(side=tk.LEFT, padx=5)
        
        # Preset Buttons
        preset_frame = tk.Frame(self.root, bg=self.bg_color)
        preset_frame.pack(pady=10)
        
        tk.Label(preset_frame, text="Quick Presets:", font=("Arial", 10),
                bg=self.bg_color, fg=self.fg_color).pack()
        
        presets_btns = tk.Frame(preset_frame, bg=self.bg_color)
        presets_btns.pack(pady=5)
        
        presets = [
            ("1 Min", 0, 1, 0),
            ("5 Min", 0, 5, 0),
            ("10 Min", 0, 10, 0),
            ("30 Min", 0, 30, 0)
        ]
        
        for text, h, m, s in presets:
            btn = tk.Button(presets_btns, text=text,
                          command=lambda h=h, m=m, s=s: self.set_preset(h, m, s),
                          bg="#555555", fg=self.fg_color,
                          font=("Arial", 9), width=8,
                          relief=tk.RAISED, bd=2,
                          activebackground="#666666")
            btn.pack(side=tk.LEFT, padx=5)
        
        # Control Buttons
        control_frame = tk.Frame(self.root, bg=self.bg_color)
        control_frame.pack(pady=20)
        
        self.start_btn = tk.Button(control_frame, text="▶ START",
                                   command=self.start_timer,
                                   bg=self.button_start, fg="white",
                                   font=("Arial", 14, "bold"),
                                   width=10, height=2,
                                   relief=tk.RAISED, bd=3,
                                   activebackground="#45a049")
        self.start_btn.pack(side=tk.LEFT, padx=10)
        
        self.pause_btn = tk.Button(control_frame, text="⏸ PAUSE",
                                   command=self.pause_timer,
                                   bg=self.button_pause, fg="white",
                                   font=("Arial", 14, "bold"),
                                   width=10, height=2,
                                   relief=tk.RAISED, bd=3,
                                   activebackground="#e68900",
                                   state=tk.DISABLED)
        self.pause_btn.pack(side=tk.LEFT, padx=10)
        
        self.reset_btn = tk.Button(control_frame, text="⟳ RESET",
                                   command=self.reset_timer,
                                   bg=self.button_reset, fg="white",
                                   font=("Arial", 14, "bold"),
                                   width=10, height=2,
                                   relief=tk.RAISED, bd=3,
                                   activebackground="#0b7dda")
        self.reset_btn.pack(side=tk.LEFT, padx=10)
        
        # Status Label
        self.status_label = tk.Label(self.root, text="Ready to start",
                                     font=("Arial", 11),
                                     bg=self.bg_color, fg="#aaaaaa")
        self.status_label.pack(pady=10)
    
    def set_preset(self, hours, minutes, seconds):
        """Set preset time values"""
        self.hours_var.set(str(hours))
        self.minutes_var.set(str(minutes))
        self.seconds_var.set(str(seconds))
        self.status_label.config(text=f"Preset: {minutes} minute(s) selected")
    
    def update_display(self):
        """Update the timer display"""
        hours = self.remaining_seconds // 3600
        minutes = (self.remaining_seconds % 3600) // 60
        seconds = self.remaining_seconds % 60
        
        time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        self.time_label.config(text=time_str)
        
        # Add blinking effect when paused
        if self.paused:
            current_color = self.time_label.cget("fg")
            new_color = self.display_fg if current_color == "#555555" else "#555555"
            self.time_label.config(fg=new_color)
        else:
            self.time_label.config(fg=self.display_fg)
    
    def timer_worker(self):
        """Background thread that counts down"""
        while self.running:
            if not self.paused and self.end_time:
                now = datetime.now()
                remaining = (self.end_time - now).total_seconds()
                
                if remaining <= 0:
                    self.remaining_seconds = 0
                    self.running = False
                    self.root.after(0, self.timer_complete)
                    break
                else:
                    self.remaining_seconds = int(remaining)
                    self.root.after(0, self.update_display)
            
            time.sleep(0.1)  # Update 10 times per second
    
    def start_timer(self):
        """Start the countdown"""
        if self.running:
            return
        
        try:
            hours = int(self.hours_var.get())
            minutes = int(self.minutes_var.get())
            seconds = int(self.seconds_var.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid numbers!")
            return
        
        total_seconds = hours * 3600 + minutes * 60 + seconds
        
        if total_seconds <= 0:
            messagebox.showwarning("Invalid Time", "Please set a time greater than 0!")
            return
        
        self.remaining_seconds = total_seconds
        self.end_time = datetime.now() + timedelta(seconds=total_seconds)
        self.running = True
        self.paused = False
        
        # Update UI
        self.start_btn.config(state=tk.DISABLED)
        self.pause_btn.config(state=tk.NORMAL, text="⏸ PAUSE")
        self.hours_spin.config(state=tk.DISABLED)
        self.minutes_spin.config(state=tk.DISABLED)
        self.seconds_spin.config(state=tk.DISABLED)
        self.status_label.config(text="Timer running...", fg="#4CAF50")
        
        # Start timer thread
        self.timer_thread = threading.Thread(target=self.timer_worker, daemon=True)
        self.timer_thread.start()
    
    def pause_timer(self):
        """Pause or resume the timer"""
        if not self.running:
            return
        
        self.paused = not self.paused
        
        if self.paused:
            self.pause_btn.config(text="▶ RESUME")
            self.status_label.config(text="Timer paused", fg="#FF9800")
        else:
            # Recalculate end time when resuming
            self.end_time = datetime.now() + timedelta(seconds=self.remaining_seconds)
            self.pause_btn.config(text="⏸ PAUSE")
            self.status_label.config(text="Timer running...", fg="#4CAF50")
    
    def reset_timer(self):
        """Reset the timer"""
        self.running = False
        self.paused = False
        self.remaining_seconds = 0
        self.end_time = None
        
        # Update display
        self.time_label.config(text="00:00:00", fg=self.display_fg)
        
        # Update UI
        self.start_btn.config(state=tk.NORMAL)
        self.pause_btn.config(state=tk.DISABLED, text="⏸ PAUSE")
        self.hours_spin.config(state=tk.NORMAL)
        self.minutes_spin.config(state=tk.NORMAL)
        self.seconds_spin.config(state=tk.NORMAL)
        self.status_label.config(text="Timer reset", fg="#aaaaaa")
    
    def timer_complete(self):
        """Called when timer reaches zero"""
        self.update_display()
        self.running = False
        self.paused = False
        
        # Update UI
        self.start_btn.config(state=tk.NORMAL)
        self.pause_btn.config(state=tk.DISABLED)
        self.hours_spin.config(state=tk.NORMAL)
        self.minutes_spin.config(state=tk.NORMAL)
        self.seconds_spin.config(state=tk.NORMAL)
        self.status_label.config(text="Time's Up! 🎉", fg="#FF5252")
        
        # Show alert
        self.root.bell()  # System beep
        messagebox.showinfo("⏰ Timer Complete", "Time's Up!\n\nYour countdown has finished.")
        
        self.status_label.config(text="Ready to start", fg="#aaaaaa")


if __name__ == "__main__":
    root = tk.Tk()
    app = CountdownTimer(root)
    root.mainloop()
