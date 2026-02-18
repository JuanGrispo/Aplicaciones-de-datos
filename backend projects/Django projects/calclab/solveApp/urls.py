from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('solveindex/',views.showSolveIndex,name='solveindex'),
    path('solveEDO/',views.showSolveEDO,name='solveedo'),
    path('solveEDOSystem/',views.showSolveEDOSystem,name='solveedosystem')
]
