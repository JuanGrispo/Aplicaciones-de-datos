from django.shortcuts import render

def show_graphics_app(request):
    return render(request, 'app_graphics.html')
