import tkinter as tk
from tkinter import scrolledtext
import webbrowser
import datetime
import random
import os

def send_message():

    user_message = entry.get().lower()

    if user_message == "":
        return

    chat_box.insert(
        tk.END,
        "🧑 You: " + user_message + "\n\n"
    )

    if user_message == "hello":

        response = "👋 Hello! How are you?"

    elif user_message == "hi":

        response = "😊 Hi there!"

    elif user_message == "good morning":

        response = "☀️ Good morning!"

    elif user_message == "good evening":

        response = "🌙 Good evening!"

    elif "what is ai" in user_message:

        response = "🤖 Artificial Intelligence is simulation of human intelligence by machines."

    elif "what is python" in user_message:

        response = "🐍 Python is a powerful programming language."

    elif "what is machine learning" in user_message:

        response = "📚 Machine Learning helps computers learn from data."

    elif "time" in user_message:

        current_time = datetime.datetime.now().strftime("%H:%M:%S")

        response = "⏰ Current time is " + current_time

    elif "date" in user_message:

        today = datetime.date.today()

        response = "📅 Today's date is " + str(today)

    elif "motivate me" in user_message:

        quotes = [

            "🔥 Believe in yourself.",
            "🚀 Success comes with practice.",
            "💪 Never stop learning.",
            "🌟 Stay positive and work hard."

        ]

        response = random.choice(quotes)

    elif "tell me a joke" in user_message:

        jokes = [

            "😂 Why do programmers prefer dark mode? Because light attracts bugs.",
            "🤣 Why was the computer cold? Because it left its Windows open.",
            "😄 Why did Python go to school? To improve its skills."

        ]

        response = random.choice(jokes)

    elif "tell me a fact" in user_message:

        facts = [

            "🤯 Python was created by Guido van Rossum.",
            "🚗 AI is used in self-driving cars.",
            "🐛 The first computer bug was an actual insect."

        ]

        response = random.choice(facts)

    elif "i am sad" in user_message:

        response = "💖 Do not give up. Every expert was once a beginner."

    elif "do you love me" in user_message:

        response = "😄 I am just an AI assistant, but you are awesome."

    elif "your name" in user_message:

        response = "🤖 My name is AI Virtual Assistant."

    elif "who are you" in user_message:

        response = "🧠 I am your personal AI Assistant created using Python."

    elif "what can you do" in user_message:

        response = "✨ I can open websites, tell jokes, motivate you and answer questions."

    elif "open google" in user_message:

        webbrowser.open("https://www.google.com")

        response = "🌐 Opening Google..."

    elif "open youtube" in user_message:

        webbrowser.open("https://www.youtube.com")

        response = "🎬 Opening YouTube..."

    elif "open github" in user_message:

        webbrowser.open("https://github.com")

        response = "💻 Opening GitHub..."

    elif "open instagram" in user_message:

        webbrowser.open("https://www.instagram.com")

        response = "📸 Opening Instagram..."

    elif "open spotify" in user_message:

        webbrowser.open("https://open.spotify.com")

        response = "🎵 Opening Spotify..."

    elif "open chatgpt" in user_message:

        webbrowser.open("https://chat.openai.com")

        response = "🤖 Opening ChatGPT..."

    elif "open calculator" in user_message:

        os.system("calc")

        response = "🧮 Opening Calculator..."

    elif "open notepad" in user_message:

        os.system("notepad")

        response = "📝 Opening Notepad..."

    elif "exit" in user_message:

        response = "👋 Goodbye!"

        chat_box.insert(
            tk.END,
            "🤖 Assistant: " + response + "\n\n"
        )

        window.after(1000, window.destroy)

        return

    else:

        response = "❌ Sorry, I did not understand that."

    chat_box.insert(
        tk.END,
        "🤖 Assistant: " + response + "\n\n"
    )

    chat_box.see(tk.END)

    entry.delete(0, tk.END)

def enter_key(event):

    send_message()

window = tk.Tk()

window.title("AI Virtual Assistant")

window.geometry("1000x700")

window.config(bg="#1e1e2f")

heading = tk.Label(
    window,
    text="🤖 AI Virtual Assistant",
    font=("Times New Roman", 30, "bold"),
    bg="#1e1e2f",
    fg="#00ffcc"
)

heading.pack(pady=20)

chat_box = scrolledtext.ScrolledText(
    window,
    width=90,
    height=25,
    font=("Times New Roman", 12),
    bg="#2b2b3c",
    fg="white",
    insertbackground="white"
)

chat_box.pack(pady=10)

chat_box.insert(
    tk.END,
    "🤖 Assistant: Hello! I am your AI Virtual Assistant.\n\n"
)

entry_frame = tk.Frame(window, bg="#1e1e2f")

entry_frame.pack(pady=10)

entry = tk.Entry(
    entry_frame,
    width=50,
    font=("Times New Roman", 15),
    bg="#2b2b3c",
    fg="white",
    insertbackground="white"
)

entry.grid(row=0, column=0, padx=10)

send_button = tk.Button(
    entry_frame,
    text="Send 🚀",
    font=("Times New Roman", 12, "bold"),
    bg="#00cc99",
    fg="black",
    padx=15,
    pady=8,
    command=send_message
)

send_button.grid(row=0, column=1)
footer = tk.Label(
    window,
    text="Developed using Python & AI",
    font=("Times New Roman", 11),
    bg="#1e1e2f",
    fg="gray"
)

footer.pack(side="bottom", pady=10)

window.bind("<Return>", enter_key)

window.mainloop()