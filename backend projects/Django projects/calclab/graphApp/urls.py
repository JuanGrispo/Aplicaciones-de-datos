from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('graphindex/',views.showGraphIndex,name='graphindex'),
]
