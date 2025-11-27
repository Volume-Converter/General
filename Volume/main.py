import tkinter as tk
from Model.model import VolumeModel
from View.view import VolumeView
from Controller.controller import VolumeController

def main():
    root = tk.Tk()

    model = VolumeModel()
    view = VolumeView(root)
    controller = VolumeController(model, view)

    view.controller = controller

    root.mainloop()


if __name__ == "__main__":
    main()
 