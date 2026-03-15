from django.urls import path
from . import views

urlpatterns=[
    path('signal_app/',views.show_signal_app,name='signal_app'),
    path('import_signal/',views.import_signal,name='import_signal'),
    path('set_filter_options/',views.set_filter_options,name='set_filter_options'),
    path('set_graph_options/',views.set_graph_options,name='set_graph_options'),
    path('download_signal/',views.download_signal,name='download_signal'),
]