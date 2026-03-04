from PIL import Image
import io
import barcode
from barcode.writer import ImageWriter

def gerarCodigoBarra(data, largura=300, altura=80, font_size=10):
    try: 
        code_class = barcode.get_barcode_class('code128')
        writer = ImageWriter()
        writer.set_options({
            "module_height": altura / 20,
            "quiet_zone": 2.0,
            "font_size": font_size,  
            "text_distance": 2.0
        })
        buffer = io.BytesIO()
        code_instance = code_class(data, writer=writer)
        code_instance.write(buffer)
        buffer.seek(0)
        img = Image.open(buffer)
        img = img.resize((largura, altura))
        return img
    except Exception as e: 
        print("Erro ao gerar código de barras:", e)
        return None