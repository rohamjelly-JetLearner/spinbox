from tkinter import *

root=Tk()
root.geometry=('100x100')

spin=Spinbox(root,from_=0,to=1000)
spin.pack()
root.mainloop()