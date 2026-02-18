from django.shortcuts import render

def show_image_app(request):
    return render(request, 'app_image.html')
