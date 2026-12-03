
from tkinter import *
from tkinter import filedialog

root = Tk()
root.title("Letter Writing App")
root.geometry("600x450")

def new():
    text.delete("1.0", END)

def open_file():
    file = filedialog.askopenfilename()
    if file:
        f = open(file, "r")
        text.delete("1.0", END)
        text.insert(END, f.read())
        f.close()

def save_file():
    file = filedialog.asksaveasfilename(defaultextension=".txt")
    if file:
        f = open(file, "w")
        f.write(text.get("1.0", END))
        f.close()

text = Text(root, width=65, height=20)
text.grid(row=0, column=0, columnspan=3)

Button(root, text="New", command=new).grid(row=1, column=0)
Button(root, text="Open", command=open_file).grid(row=1, column=1)
Button(root, text="Save As", command=save_file).grid(row=1, column=2)

root.mainloop()
