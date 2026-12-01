
from tkinter import *
from tkinter import ttk
root = Tk()
root.attributes('-fullscreen', True)
frm = ttk.Frame(root, padding=50)
frm.grid()
ttk.Label(frm, text="Hello World!").grid(column=0, row=0)
ttk.Button(frm, text="Quit", command=root.destroy).grid(column=1, row=0)
ttk.Label(frm, text="Erick!").grid(column=2, row=1)

root.mainloop()


