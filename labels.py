import tkinter as tk

def create_labels(root):
    """
    Label Widget
    """

    # 6. Anchored text inside fixed-size label
    label5 = tk.Label(
        root,
        text="My Hobbies and Interest:",
        fg="#fff",
        font=("Times New Roman", 20),  # \n = line break
        anchor= ['w'],#how ultiple lines are aligned: LEFT, RIGHT, or CENTER
        width= 60,
        height= 1,
        bg= "#000000"
    )
    label5.pack(pady=0)

  