import tkinter
from PIL import Image, ImageTk  # Correct way to import both


class TestGUI:
    def __init__(self):
        self.root = tkinter.Tk()
        self.root.title("Food Viewer")
        self.root.minsize(400, 300)

        # Create frames
        self.img_frame = tkinter.Frame(self.root)
        self.rbdBtn_frame = tkinter.Frame(self.root)

        # 1. Load Images (Note: Image.open is from PIL.Image)
        self.imgOne = ImageTk.PhotoImage(Image.open("chicken.jpg").resize((400, 300)))
        self.imgTwo = ImageTk.PhotoImage(Image.open("pie.jpg").resize((400, 300)))
        self.imgThree = ImageTk.PhotoImage(Image.open("pizza.jpg").resize((350, 300)))
        self.imgFour = ImageTk.PhotoImage(Image.open("steak.jpg").resize((300, 300)))

        # 2. Create Label (Don't .pack() on the same line as creation)
        self.lbl = tkinter.Label(self.img_frame, image=self.imgOne)
        self.lbl.pack()

        # 3. Radio buttons logic
        self.var = tkinter.IntVar(value=1)

        # Create buttons and link them to on_radio_select
        options = [("Chicken", 1), ("Pie", 2), ("Pizza", 3), ("Steak", 4)]
        for text, val in options:
            tkinter.Radiobutton(self.rbdBtn_frame, text=text, variable=self.var,
                                value=val, command=self.on_radio_select).pack(side='left')

        self.img_frame.pack()
        self.rbdBtn_frame.pack()

        self.root.mainloop()

    def on_radio_select(self):
        selection = self.var.get()

        # Use .config() to swap the images based on selection
        if selection == 1:
            self.lbl.config(image=self.imgOne)
        elif selection == 2:
            self.lbl.config(image=self.imgTwo)
        elif selection == 3:
            self.lbl.config(image=self.imgThree)
        elif selection == 4:
            self.lbl.config(image=self.imgFour)


if __name__ == '__main__':
    TestGUI()
