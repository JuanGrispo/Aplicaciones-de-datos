from django.urls import path
from . import views

urlpatterns=[
    path('csv_app/',views.show_csv_app,name='csv_app'),
    path('import_csv/',views.import_csv,name='import_csv'),
    path('set_options/',views.set_options,name='set_options'),
    path('set_statistics_options/',views.set_statistics_options,name='set_statistics_options'),
    path('set_matrix_options/',views.set_matrix_options,name='set_matrix_options'),
    path('set_cleaning_options/',views.set_cleaning_options,name='set_cleaning_options'),
    path("download_csv/", views.download_csv, name="download_csv")
]