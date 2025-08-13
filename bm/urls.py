from django.urls import path
from . import views

urlpatterns = [
    path('', views.supplier_file_upload, name='supplier_file_upload'),
    path("measurement", views.measurement, name='measurement'),
    path("customer", views.customer, name = "customer"),
    path("view_measurements", views.view_measurements, name = "view_measurements"),
]