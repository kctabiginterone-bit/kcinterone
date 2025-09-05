import tkinter as tk
from PIL import Image, ImageTk

def create_image_widgets(root):
    """
    Image widgets
    """

      # 6. Multiple images in a row
    frame = tk.Frame(root, bg=root["bg"])
    frame.pack(pady=10)
    for i in range(1):
        img = Image.open("assets/images/kim1.jpg").resize((160, 160))
        photo = ImageTk.PhotoImage(img)
        lbl = tk.Label(frame, image=photo, bg=root["bg"])
        lbl.image = photo
        lbl.pack(side="left", padx=5)
    for i in range(1):
        img = Image.open("assets/images/kim2.jpg").resize((160, 160))
        photo = ImageTk.PhotoImage(img)
        lbl = tk.Label(frame, image=photo, bg=root["bg"])
        lbl.image = photo
        lbl.pack(side="left", padx=5)
    for i in range(1):
        img = Image.open("assets/images/kim3.jpg").resize((160, 160))
        photo = ImageTk.PhotoImage(img)
        lbl = tk.Label(frame, image=photo, bg=root["bg"])
        lbl.image = photo
        lbl.pack(side="left", padx=5)
    for i in range(1):
        img = Image.open("assets/images/kim4.jpg").resize((160, 160))
        photo = ImageTk.PhotoImage(img)
        lbl = tk.Label(frame, image=photo, bg=root["bg"])
        lbl.image = photo
        lbl.pack(side="left", padx=5)
    for i in range(1):
        img = Image.open("assets/images/kim5.jpg").resize((160, 160))
        photo = ImageTk.PhotoImage(img)
        lbl = tk.Label(frame, image=photo, bg=root["bg"])
        lbl.image = photo
        lbl.pack(side="left", padx=5)