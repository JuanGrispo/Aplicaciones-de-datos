import base64

from django.shortcuts import render
from . import utils
from django.http import HttpResponse

def show_image_app(request):
    options=False
    image_data=None

    return render(request, 'app_image.html', {'options': options, 'image_data': image_data})


def import_image(request):
    options=True
    image_data=None

    if request.method == "POST" and request.FILES.get("image_file"):
        options=True
        img_file=request.FILES["image_file"]

        #Procedimiento para obtener la imagen en formato base64 para mostrarla en el html
        image_b64=utils.get_image_data(img_file)
        #devolvemos la imagen en formato base64 para mostrarla en el html
        image_data=f"data:image/png;base64,{image_b64}"

        #Guardamos la imagen en la sesión
        request.session["image"]=image_b64

    return render(request, 'app_image.html', {'options': options, 'image_data': image_data})

def set_dim_options(request):
    options=True
    image_data=None

    #obtenemos la imagen a partir de la sesión
    image_b64=request.session.get("image")

    if request.method == "POST":
        #Valores introducidos de las nuevas dimensiones y rotación
        width=request.POST.get("width")
        height=request.POST.get("height")
        rotate=request.POST.get("rotate")

        if image_b64:
            image_b64_new=utils.transform_image_dim(image_b64, width, height, rotate)
            image_data=f"data:image/png;base64,{image_b64_new}"
            #guardamos el resultado en sesion
            request.session["image"]=image_b64_new

        


    return render(request, 'app_image.html', {'options': options, 'image_data': image_data})

def set_visual_options(request):
    options=True
    image_data=None

    #obtenemos la imagen a partir de la sesión
    image_b64=request.session.get("image")

    if request.method == "POST":
        #Parámetros del panel de opciones visuales
        bright=request.POST.get("bright")
        contrast=request.POST.get("contrast")
        sharpening=request.POST.get("sharpening")
        saturation=request.POST.get("saturation")
        blur=request.POST.get("blur")
        color_option=request.POST.get("colorOption")

        if image_b64:
            image_b64_new=utils.transform_image_visual(image_b64, bright, contrast, sharpening, saturation, blur, color_option)
            image_data=f"data:image/png;base64,{image_b64_new}"
            #guardamos el resultado en sesion
            request.session["image"]=image_b64_new

    return render(request, 'app_image.html', {'options': options, 'image_data': image_data})


def download_image(request):
    options=True
    image_data=None

    #obtenemos la imagen a partir de la sesión
    image_b64=request.session.get("image")

    if image_b64:
        #decodificamos la imagen de base64 a bytes
        img_bytes=base64.b64decode(image_b64)
        #creamos una respuesta HTTP con el contenido de la imagen
        response=HttpResponse(img_bytes, content_type="image/png")
        response['Content-Disposition'] = 'attachment; filename="edited_image.png"'
        return response

