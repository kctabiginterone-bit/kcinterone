import tkinter as tk
from PIL import Image, ImageTk

  
def hello(root):
  
    label1 = tk.Label(
        root,
        fg="#fff",
        bg="#000000",
        text="Student Portfolio",
        width=50, height=1,
        font=("Times New Roman", 30)
    )
    label1.pack(),"\n"

    img = Image.open("assets/images/lisa.jpg").resize((250, 250))
    photo = ImageTk.PhotoImage(img)
    img_text_frame = tk.Frame(root, bg="#000000")
    img_text_frame.pack(pady=(10,0))
    img_label = tk.Label(
        img_text_frame,
        image=photo,
        width=200, height=0,
        bg="#000000"
    )
    img_label.image = photo  # Keep a reference to avoid garbage collection
    img_label.pack(side="left", padx=(150))

    text_label = tk.Label(
    img_text_frame,
    text="Full Name: Kc T. Interone\n"
        "\n"
         "Age: 19\n"
         "\n"
         "Gender: Female\n"
         "\n"
         "Course: Bachelor of Science in Information of Technology\n"
         "\n"
         "College: College of Computer Science\n"
         "\n"
         "Contact: kctabig.interone@my.smciligan.edu.ph|09057910131\n"
         "\n"
         "Hobbies: Dancing, Drawing, Watching movies/Series\n"
            "\n"
         "Interest: Jennie kim, Money\n",
    justify="left",
    width=100, height=20,
    font=("Times New Roman", 12),
    fg="#fff",
    bg="#000000"
)
    text_label.pack(side="left", padx=(50, 0))

    label2 = tk.Label(
        root,
        text="About Me:",
        fg="#fff",
        font=("Times New Roman", 20),  # \n = line break
        anchor= ['w'],#how ultiple lines are aligned: LEFT, RIGHT, or CENTER
        width= 60,
        height= 1,
        bg= "#000000"
    )
    label2.pack(pady=0),"\n"
