from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('dataindex/',views.showDataIndex,name='dataindex')
]
