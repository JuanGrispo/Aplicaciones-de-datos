from django.shortcuts import render,redirect

def home(request):
    if request.user.is_authenticated:
        return redirect('index') #Redirect to index page if the user is authenticated
    return render(request, 'home.html')

def index(request):
    return render(request, 'index.html')