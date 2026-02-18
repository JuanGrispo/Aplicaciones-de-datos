from django.shortcuts import render
from django.http import HttpResponse

#Vista para mostrar el indice o index
def showIndex(request):
    return render(request, '../templates/home.html')