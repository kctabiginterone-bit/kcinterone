import tkinter as tk
from tkinter import font

def create_text_widgets(root):
    """
    Text widget
    """
    # 1. Basic Text widget

    txt1 = tk.Text(
        root,
        font=("Times New Roman", 14),
        fg="#fff",
        bg= "#000000",
        width=100,   # width in characters
        height=5,    # height in lines
        wrap="word",  # makes text wrap instead of going off screen
        bd=0,
        highlightthickness=0,
    )

    txt1.insert("1.0", 
        "I usually spend my time dancing like I’m in a dance studio, "
        "binge-watching movies like it’s my full-time job, "
        "and only picking up a pencil to draw when I’m literally bored to death. "
        "As for my interests, let’s just say I’ve got two main priorities in life: "
        "Jennie Kim, because she’s basically my queen, and money, "
        "because let’s be real—Netflix subscriptions and snacks don’t pay for themselves."
    )

    # Make it read-only
    txt1.config(state="disabled")

    txt1.pack(pady=10)



if __name__ == "__main__":
    root = tk.Tk()
    root.title("My Hobbies and Interests")

    create_text_widgets(root)

    root.mainloop()
  