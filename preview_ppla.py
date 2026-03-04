from PIL import Image, ImageDraw
from barcode_utils import gerarCodigoBarra
from popup import previewEtiqueta

def gerar_preview_ppla(codigo):
    largura, altura = 600, 600
    imagem = Image.new("RGB", (largura, altura), "white")
    draw = ImageDraw.Draw(imagem)

    for linha in codigo.splitlines():
        linha = linha.strip()
        if linha.startswith("A"):
            p = linha[1:].split(",")
            if len(p) >= 7:
                x, y = int(p[0]), int(p[1])
                texto = ",".join(p[7:])
                draw.text((x, y), texto, fill="black")
        elif linha.startswith("B"):
            p = linha[1:].split(",")
            if len(p) >= 7:
                x, y = int(p[0]), int(p[1])
                data_bc = ",".join(p[8:]).replace('"', '')
                img_bc = gerarCodigoBarra(data_bc, largura=300, altura=100, font_size=1)
                if img_bc:
                    imagem.paste(img_bc, (x, y))

    previewEtiqueta(imagem)