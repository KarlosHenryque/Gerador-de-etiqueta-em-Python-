import tkinter as tk
from preview_zpl import gerar_preview_zpl
from preview_ppla import gerar_preview_ppla

def criar_interface():
    root = tk.Tk()
    root.title("Simulador de Etiqueta")

    tipo_etiqueta = tk.StringVar(value="ZPL")

    # Seleção do tipo
    frame_tipo = tk.Frame(root)
    frame_tipo.pack(pady=10)
    tk.Label(frame_tipo, text="Tipo de Etiqueta:", font=("Arial", 12, "bold")).pack(pady=(0, 5))
    tk.Radiobutton(frame_tipo, text="ZPL (Zebra)", variable=tipo_etiqueta, value="ZPL").pack(side=tk.LEFT, padx=5)
    tk.Radiobutton(frame_tipo, text="PPLA (Argox)", variable=tipo_etiqueta, value="PPLA").pack(side=tk.LEFT, padx=5)
    
    # Campo de entrada
    tk.Label(root, text="Cole o código da etiqueta:", font=('Arial', 12, 'bold')).pack(pady=5)
    entrada_codigo = tk.Text(root, height=15, width=70)
    entrada_codigo.pack(padx=10, pady=10)

    # Função para limpar o input 
    def limpar_input(*args):
        entrada_codigo.delete(1.0, tk.END)

    tipo_etiqueta.trace_add("write", limpar_input)

    # Botão gerar
    def acao_gerar():
        tipo = tipo_etiqueta.get()
        conteudo = entrada_codigo.get("1.0", tk.END).strip()
        if tipo == "ZPL":
            gerar_preview_zpl(conteudo)
        else:
            gerar_preview_ppla(conteudo)

    tk.Button(root, text="Gerar Preview", command=acao_gerar, bg="green", fg="white", font=25).pack(pady=15)

    return root