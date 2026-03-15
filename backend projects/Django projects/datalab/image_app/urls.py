from django.urls import path
from . import views

urlpatterns=[
    path('image_app/',views.show_image_app,name='image_app'),
    path('import_image/',views.import_image,name='import_image'),
    path('set_dim_options/',views.set_dim_options,name='set_dim_options'),
    path('set_visual_options/',views.set_visual_options,name='set_visual_options'),
    path('download_image/',views.download_image,name='download_image')
]