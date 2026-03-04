from interface import criar_interface
from PIL import ImageTk
import ctypes

myappid = 'Calculadora 1.0'
ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)

if __name__ == "__main__":
    root = criar_interface()
    icone_img = ImageTk.PhotoImage(file="assets/icon.png")
    root.iconphoto(True, icone_img)
    root.mainloop()