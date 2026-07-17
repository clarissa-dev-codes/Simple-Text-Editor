import sys
from tkinter import *
from tkinter import font as tkfont
from tkinter.filedialog import FileDialog

def saveas():
    t = text.get("1.0", "end-1c")
    savelocation = FileDialog.asksaveasfilename()
    if savelocation:
        file1 = open(savelocation, "w+")
        file1.write(t)
        file1.close()

def change_font(font_name):
    text.config(font=(font_name, 12))

root = Tk("Text Editor")


text = Text(root)
text.grid(row=0, column=0, columnspan=2)

button = Button(root, text="Save", command=saveas)
button.grid(row=1, column=0)

font_menu_button = Menubutton(root, text="Font")
font_menu_button.grid(row=1, column=1)

system_fonts = sorted(list(set(tkfont.families())))
clean_fonts = [f for f in system_fonts if f and not f.startswith("@")]

selected_font = StringVar(root)
selected_font.set("Arial")

font_menu = OptionMenu(root,selected_font, *clean_fonts, command=change_font)
font_menu.grid(row=1, column=1, sticky="ew")

root.mainloop()
