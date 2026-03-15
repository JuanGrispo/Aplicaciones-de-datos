import base64
from PIL import Image, ImageEnhance,ImageFilter, ImageOps
import io
from django.http import HttpResponse

#Función para obtener la imagen en formato base64
def get_image_data(img_file):
    #abrimos la imagen
    img=Image.open(img_file)
    #la guardamos en memoria
    buffer=io.BytesIO()
    img.save(buffer,format="PNG")
    #la convertimos en base64
    img_b64=base64.b64encode(buffer.getvalue()).decode("utf-8")
    return img_b64



def transform_image_dim(image_b64, width, height, rotate):
    #decodificamos la imagen de base64 a bytes
    img_bytes=base64.b64decode(image_b64)
    #la abrimos con PIL
    img=Image.open(io.BytesIO(img_bytes))

    #transformamos la imagen con las nuevas dimensiones y rotación
    if width and height:
        img=img.resize((int(width), int(height)))
    if rotate:
        img=img.rotate(int(rotate))

    #guardamos la imagen transformada en memoria
    buffer=io.BytesIO()
    img.save(buffer,format="PNG")
    #la convertimos en base64 para mostrarla en el html
    img_b64=base64.b64encode(buffer.getvalue()).decode("utf-8")
    return img_b64

def transform_image_visual(image_b64,bright, contrast, sharpening, saturation, blur, color_option):
    #decodificamos la imagen de base64 a bytes
    img_bytes=base64.b64decode(image_b64)
    #la abrimos con PIL
    img=Image.open(io.BytesIO(img_bytes))
    #transformamos la imagen con las nuevas opciones visuales
    #A implementar: bright, contrast, sharpening, saturation, blur, color_option
    try:
        if bright:
            enhancer = ImageEnhance.Brightness(img)
            img = enhancer.enhance(float(bright)/100)
        if contrast:
            enhancer = ImageEnhance.Contrast(img)
            img = enhancer.enhance(float(contrast)/100)
        if sharpening:
            enhancer = ImageEnhance.Sharpness(img)
            img = enhancer.enhance(float(sharpening)/100)
        if saturation:
            enhancer = ImageEnhance.Color(img)
            img = enhancer.enhance(float(saturation)/100)
        if blur:
            img = img.filter(ImageFilter.GaussianBlur(radius=float(blur)/100))
        if color_option:
            if color_option == "baw":
                img = img.convert("L")
            elif color_option == "sepia":
                sepia_img = Image.new("RGB", img.size)
                pixels = img.load()
                sepia_pixels = sepia_img.load()
                for i in range(img.width):
                    for j in range(img.height):
                        r, g, b = pixels[i, j]
                        tr = int(0.393 * r + 0.769 * g + 0.189 * b)
                        tg = int(0.349 * r + 0.686 * g + 0.168 * b)
                        tb = int(0.272 * r + 0.534 * g + 0.131 * b)
                        sepia_pixels[i, j] = (min(tr, 255), min(tg, 255), min(tb, 255))
                img = sepia_img
            elif color_option == "neg":
                img = ImageOps.invert(img)
        
        #guardamos la imagen transformada en memoria
        buffer=io.BytesIO()
        img.save(buffer,format="PNG")
        #la convertimos en base64 para mostrarla en el html
        img_b64=base64.b64encode(buffer.getvalue()).decode("utf-8")
        return img_b64
    except Exception as e:
        print(f"Error applying visual transformations: {e}")
        return image_b64


