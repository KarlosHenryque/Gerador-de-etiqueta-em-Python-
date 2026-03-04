from interface import criar_interface
from PIL import ImageTk, Image
import ctypes
import sys
import os

myappid = 'Calculadora 1.0'
ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)

if __name__ == "__main__":
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.abspath(".")
    
    icon_path = os.path.join(base_path, "assets", "icon.png")

    root = criar_interface()
    icone_img = ImageTk.PhotoImage(Image.open(icon_path))
    root.iconphoto(True, icone_img)
    root.mainloop()