import tkinter as tk

class VolumeView:
    def __init__(self, root):
        self.root = root
        self.controller = None

        root.title("Volume Converter")
        root.geometry("420x420")
        root.configure(bg="#E8ECF1")   

        title = tk.Label(root, text="Volume Converter",
                         font=("Segoe UI", 20, "bold"),
                         bg="#E8ECF1", fg="#2E3A59")
        title.pack(pady=15)

        input_frame = tk.Frame(root, bg="#E8ECF1")
        input_frame.pack(pady=5)

        self.label_input = tk.Label(input_frame,
                                    text="Enter value:",
                                    font=("Segoe UI", 12),
                                    bg="#E8ECF1",
                                    fg="#2E3A59")
        self.label_input.pack()

        self.entry_value = tk.Entry(input_frame,
                                    font=("Segoe UI", 14),
                                    justify="center",
                                    bd=2,
                                    relief="groove",
                                    width=18)
        self.entry_value.pack(pady=5)

        self.result_label = tk.Label(root, text="",
                                     font=("Segoe UI", 14),
                                     bg="#E8ECF1",
                                     fg="#1A73E8")
        self.result_label.pack(pady=10)

        separator = tk.Frame(root, height=2, bd=0, bg="#C3CBD9")
        separator.pack(fill="x", padx=20, pady=10)

        btn_frame = tk.Frame(root, bg="#E8ECF1")
        btn_frame.pack(pady=5)

        self.make_button(btn_frame, "Liters -> Milliliters", 1)
        self.make_button(btn_frame, "Milliliters -> Liters", 2)
        self.make_button(btn_frame, "Liters -> Cubic meters", 3)
        self.make_button(btn_frame, "Cubic meters -> Liters", 4)

    def make_button(self, parent, text, code):
        btn = tk.Button(parent,
                        text=text,
                        width=28,
                        height=1,
                        font=("Segoe UI", 11),
                        bg="#4A90E2",
                        fg="white",
                        activebackground="#6BA8E5",
                        activeforeground="white",
                        relief="solid",
                        bd=0,
                        command=lambda: self.controller.convert(code))
        btn.pack(pady=6)

    def get_value(self):
        return self.entry_value.get()

    def show_result(self, text):
        self.result_label.config(text=text, fg="#1A73E8")

    def show_error(self, msg):
        self.result_label.config(text=f"ERR: {msg}", fg="#D93025")
