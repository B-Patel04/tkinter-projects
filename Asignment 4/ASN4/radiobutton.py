import tkinter as tk

root = tk.Tk()
root.title("the Radiobutton widget")
root.minsize(300,200)



radio_a = tk.Radiobutton(root,text="Chicken", value=1).pack(side=tk.LEFT,padx=10)
radio_b = tk.Radiobutton(root,text="Pie", value=2).pack(side=tk.LEFT,padx=10)
radio_c = tk.Radiobutton(root,text="Pizza", value=3).pack(side=tk.LEFT,padx=10)
radio_d = tk.Radiobutton(root,text="Steak", value=4).pack(side=tk.LEFT,padx=10)


root.mainloop()