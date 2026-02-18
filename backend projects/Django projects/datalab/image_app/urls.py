from django.urls import path
from . import views

urlpatterns=[
    path('image_app/',views.show_image_app,name='image_app')
]