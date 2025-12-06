import tkinter as tk
from tkinter import ttk, scrolledtext, filedialog, messagebox
import threading
import time
from datetime import datetime
import random

BOT_NAME = "Smart AI Bot"

class OfflineChatBot(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(BOT_NAME)
        self.geometry("760x560")
        self.configure(bg="#f5f6fa")

        self.chat_history = []
        self._build_ui()

        self.bot_say("Hello! I'm your Smart AI Bot. How can I help you today?", initial=True)

    # -------------------- UI BUILD ------------------------
    def _build_ui(self):
        top = ttk.Frame(self)
        top.pack(fill="x", padx=12, pady=(12,6))

        title = ttk.Label(top, text=BOT_NAME, font=("Segoe UI", 16, "bold"))
        title.pack(side="left")

        btn_frame = ttk.Frame(top)
        btn_frame.pack(side="right")

        ttk.Button(btn_frame, text="Save Chat", command=self.save_chat).pack(side="left", padx=4)
        ttk.Button(btn_frame, text="Clear Chat", command=self.clear_chat).pack(side="left", padx=4)

        mid = ttk.Frame(self)
        mid.pack(fill="both", expand=True, padx=12, pady=6)

        self.chat_area = scrolledtext.ScrolledText(
            mid, wrap="word", state="disabled", font=("Segoe UI", 11)
        )
        self.chat_area.pack(fill="both", expand=True)

        bottom = ttk.Frame(self)
        bottom.pack(fill="x", padx=12, pady=(6,12))

        quick = ttk.Frame(bottom)
        quick.pack(fill="x", pady=(0,6))

        for q in ["Hello", "How are you?", "Tell a joke", "What can you do?", "Help"]:
            ttk.Button(quick, text=q, command=lambda t=q: self.send_quick(t)).pack(side="left", padx=4)

        entry_frame = ttk.Frame(bottom)
        entry_frame.pack(fill="x")

        self.entry = ttk.Entry(entry_frame, font=("Segoe UI", 11))
        self.entry.pack(side="left", fill="x", expand=True, ipady=6, padx=(0,8))
        ttk.Button(entry_frame, text="Send", command=self.on_send).pack(side="right")

        self.status = ttk.Label(self, text="Ready", anchor="w")
        self.status.pack(fill="x", padx=12, pady=(0,8))

    # -------------------- CHAT LOGIC ------------------------
    def append_chat(self, who, text):
        ts = datetime.now().strftime("%H:%M")
        self.chat_area.configure(state="normal")
        self.chat_area.insert("end", f"{who} [{ts}]: {text}\n")
        self.chat_area.configure(state="disabled")
        self.chat_area.see("end")

    def bot_say(self, text, initial=False):
        def run():
            self.status.config(text="Bot is typing...")
            time.sleep(0.5 if initial else 0.3)
            self.append_chat(BOT_NAME, text)
            self.status.config(text="Ready")
        threading.Thread(target=run, daemon=True).start()

    def send_quick(self, text):
        self.entry.delete(0, "end")
        self.entry.insert(0, text)
        self.on_send()

    def on_send(self):
        msg = self.entry.get().strip()
        if not msg:
            return

        self.entry.delete(0, "end")
        self.append_chat("You", msg)

        threading.Thread(target=self.generate_response, args=(msg,), daemon=True).start()

    # -------------------- OFFLINE AI BRAIN ------------------------
    def generate_response(self, user_msg):
        response = self.ai_response(user_msg.lower())
        self.bot_say(response)

    def ai_response(self, msg):
        # Greetings
        if any(w in msg for w in ["hello", "hi", "hey"]):
            return random.choice([
                "Hello! How can I help you?",
                "Hey there! What's up?",
                "Hi! Nice to see you."
            ])

        # How are you
        if "how are you" in msg:
            return "I'm doing great! Thanks for asking."

        # Help
        if "help" in msg:
            return "I can chat, tell jokes, give time/date, solve math, and more."

        # Joke
        if "joke" in msg:
            jokes = [
                "Why don't robots get tired? Because they recharge!",
                "I tried to catch fog yesterday. I mist.",
                "Why was the math book sad? Too many problems!"
            ]
            return random.choice(jokes)

        # Time
        if "time" in msg:
            return "Current time is " + datetime.now().strftime("%I:%M %p")

        # Date
        if "date" in msg:
            return "Today is " + datetime.now().strftime("%B %d, %Y")

        # Math
        if "calculate" in msg or "solve" in msg:
            try:
                expr = msg.replace("calculate", "").replace("solve", "").strip()
                return f"The result is: {eval(expr)}"
            except:
                return "Sorry, I couldn't calculate that."

        # Who are you
        if "who are you" in msg:
            return "I'm an offline smart AI bot created to help you."

        # Default
        return "I’m not sure about that, but I'm learning! Ask me something else."

    # -------------------- SAVE / CLEAR ------------------------
    def clear_chat(self):
        sel
