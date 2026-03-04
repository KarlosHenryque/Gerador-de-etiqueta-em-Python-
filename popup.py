import tkinter as tk
from PIL import ImageTk

def previewEtiqueta(imagem):
    popup = tk.Toplevel()
    popup.title("Preview da Etiqueta")
    img_tk = ImageTk.PhotoImage(imagem)
    label_popup = tk.Label(popup, image=img_tk)
    label_popup.image = img_tk
    label_popup.pack(padx=20, pady=20)