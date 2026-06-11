from django.urls import path
from . import views

urlpatterns=[
    path('',views.testview),
    path('index/',views.graphAppView,name='graphAppView'),
]