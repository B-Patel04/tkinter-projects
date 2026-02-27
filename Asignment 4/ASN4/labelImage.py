import tkinter as tk
from PIL import Image, ImageTk

root = tk.Tk()

img1 = Image.open("chicken.jpg")
img1 = img1.resize((400, 300))
imgOne = ImageTk.PhotoImage(img1)

img2 = Image.open("pie.jpg")
img2 = img2.resize((400, 300))
imgTwo = ImageTk.PhotoImage(img2)

img3 = Image.open("pizza.jpg")
img3 = img3.resize((350, 300))
imgThree = ImageTk.PhotoImage(img3)

img4 = Image.open("steak.jpg")
img4 = img4.resize((300, 300))
imgFour = ImageTk.PhotoImage(img4)

label = tk.Label(root, image = imgOne)
label.pack()


root.mainloop()