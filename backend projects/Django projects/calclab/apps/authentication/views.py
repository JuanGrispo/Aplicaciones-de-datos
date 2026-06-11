from django.shortcuts import render,redirect
from django.views.generic import View
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import login, logout,authenticate
from django.contrib import messages

# Create your views here.
#Register class view
class RegisterView(View):
    def get(self, request):
        #User register form
        form=UserCreationForm()
        return render(request, 'register.html', {'form': form})
    
    #Process the registration form
    def post(self, request):
        #data entered from the form
        form=UserCreationForm(request.POST)

        if form.is_valid():
            user_saved=form.save() #Save user in bbdd

            #Login
            login(request, user_saved)

            #Redirect to index page
            return redirect('index')

        else:
            for error in form.errors.values():
                messages.error(request, error) #Show error messages
            return render(request, 'register.html', {'form': form}) #Show the form again


#Logout view
def logoutView(request):
    logout(request) #logout the user
    return redirect('home') #Redirect to home page

def loginView(request):
    if request.method=="POST":
        #Authentication form with the data entered by the user
        form=AuthenticationForm(data=request.POST)
        if form.is_valid():
            name=form.cleaned_data.get("username")
            passwd=form.cleaned_data.get("password")

            #Autentico al usuario
            user_auth=authenticate(username=name, password=passwd) #Authenticate user

            #Inicio sesion
            if user_auth is not None:
                login(request, user_auth) #Login the user
                return redirect("index") #Redirect to the index page after logging in
            else:
                messages.error(request, "User not valid") #Show an error message if the user is not valid
        else:
            messages.error(request, "Incorrect information") #Show an error message if the form is not valid
    
    form=AuthenticationForm()
    #Voy a otro template para mostrar el formulario de inicio
    return render(request, 'login.html', {'form': form})