from django.urls import path
from . import views

urlpatterns=[
    path('graphics_app/',views.show_graphics_app,name='graphics_app')
]