from django.urls import path
from . import views

urlpatterns=[
    #Las vistas basadas en clases se llaman con as_view() para convertirlas en vistas basadas en funciones
    path('register/',views.RegisterView.as_view(),name="Register"),
    path('logout/',views.logoutView,name="Logout"),
    path('login/',views.loginView,name="Login"),
]
