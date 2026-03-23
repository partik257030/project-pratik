import tkinter as tk
from tkinter import scrolledtext
import random

# Knowledge base
responses = {
    "hello": ["Hi there!", "Hello! How can I help you?", "Hey! What's up?"],
    "how are you": ["I'm doing great!", "Feeling like a bot should--awesome!", "All good, thanks for asking!"],
    "your name": ["My name is PyBot", "You can call me PyBot", "I'm PyBot, your assistant."],
    "bye": ["Goodbye", "See you later!", "Bye! Have a nice day!"]
}


def get_response(user_msg: str) -> str:
    """Return a response based on keywords; fallback if none matched."""
    user_msg = user_msg.lower().strip()
    # Try exact matches first, then keyword contains
    if user_msg in responses:
        return random.choice(responses[user_msg])

    # Check if any key is a substring of user message
    for key, vals in responses.items():
        if key in user_msg:
            return random.choice(vals)

    return "Sorry, I don't understand that."


def send_message(event=None):
    user_msg = entry.get().strip()
    if user_msg == "":
        return

    # make chat window writable, insert messages, then make it readonly again
    chat_window.config(state=tk.NORMAL)
    chat_window.insert(tk.END, "You: " + user_msg + "\n", "user")
    chat_window.see(tk.END)

    entry.delete(0, tk.END)

    bot_msg = get_response(user_msg)
    chat_window.insert(tk.END, "PyBot: " + bot_msg + "\n\n", "bot")
    chat_window.see(tk.END)
    chat_window.config(state=tk.DISABLED)


# GUI setup
root = tk.Tk()
root.title("PyBot - Chatbot")
root.geometry("450x550")

chat_window = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=50, height=20, font=("Arial", 12))
chat_window.pack(pady=10, padx=10)
chat_window.tag_config("user", foreground="blue")
chat_window.tag_config("bot", foreground="green")
chat_window.config(state=tk.DISABLED)  # make read-only for user

# Frame to hold entry + button horizontally
input_frame = tk.Frame(root)
input_frame.pack(pady=5, padx=10, fill=tk.X)

entry = tk.Entry(input_frame, width=30, font=("Arial", 14))
entry.pack(side=tk.LEFT, padx=(0, 5), expand=True, fill=tk.X)
entry.focus_set()

send_btn = tk.Button(input_frame, text="Send", command=send_message, width=10, bg="lightblue")
send_btn.pack(side=tk.LEFT)

# Bind Enter key to send message
root.bind("<Return>", send_message)

root.mainloop()