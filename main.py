import tkinter as tk
from utils.center_window import center_window
from widgets.hello import hello
from widgets.labels import create_labels
from widgets.text import create_text_widgets
from widgets.image import create_image_widgets

class MyApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Tkinter Label Demo")
        self.configure(bg="#000000")

        center_window(self, 1000, 1000),
        hello(self)
        create_text_widgets(self)
        create_labels(self)
        create_image_widgets(self)


def main():
    app = MyApp()
    app.mainloop()

main()
