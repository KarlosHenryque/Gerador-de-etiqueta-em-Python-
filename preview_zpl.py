from PIL import Image, ImageDraw, ImageFont
from barcode_utils import gerarCodigoBarra
from popup import previewEtiqueta

def gerar_preview_zpl(codigo_zpl):
    largura, altura = 600, 400
    imagem = Image.new("RGB", (largura, altura), "white")
    draw = ImageDraw.Draw(imagem)

    try:
        fonte_grande = ImageFont.truetype("arial.ttf", 40)
        fonte_media = ImageFont.truetype("arial.ttf", 30)
        fonte_pequena = ImageFont.truetype("arial.ttf", 25)
    except:
        fonte_grande = fonte_media = fonte_pequena = ImageFont.load_default()

    linhas = codigo_zpl.splitlines()
    for i, linha in enumerate(linhas):
        linha = linha.strip()
        if linha.startswith("^FO") and "^A0" in linha:
            partes = linha.replace("^FO","").split("^A0,")
            x_y = partes[0].split(",")
            x, y = int(x_y[0]), int(x_y[1])
            tamanho_partes = partes[1].split(",")
            altura_font = int(tamanho_partes[1])
            if altura_font >= 40:
                fonte = fonte_grande
            elif altura_font >= 30:
                fonte = fonte_media
            else:
                fonte = fonte_pequena
            texto = linha.split("^FD")[1].split("^FS")[0]
            draw.text((x, y), texto, fill="black", font=fonte)
        elif linha.startswith("^FO") and "^BC" in linha:
            pos = linha.replace("^FO","").split("^BC")[0]
            x, y = map(int, pos.split(","))
            if i + 1 < len(linhas):
                prox_linha = linhas[i+1].strip()
                if prox_linha.startswith("^FD") and "^FS" in prox_linha:
                    codigo_barra = prox_linha.replace("^FD","").replace("^FS","")
                    img_bc = gerarCodigoBarra(codigo_barra, largura=300, altura=80)
                    if img_bc:
                        imagem.paste(img_bc, (x, y))

    previewEtiqueta(imagem)