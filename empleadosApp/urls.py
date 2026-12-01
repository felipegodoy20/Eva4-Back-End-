from django.urls import path
from . import views

urlpatterns = [
    path('api/trabajadores/', views.lista_empleados),
    path('api/trabajadores/<int:pk>/', views.detalle_empleado),
    path('', views.index),
]