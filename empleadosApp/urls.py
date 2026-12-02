from django.urls import path
from . import views

app_name = 'trabajadores'

urlpatterns = [
    # Front end con JWT (fetch)
    path('', views.index, name='inicio'),

    # CRUD con templates de Django
    path('web/', views.listar_empleados, name='empleados'),
    path('web/agregar/', views.agregar_empleado, name='agregar'),
    path('web/editar/<int:id>/', views.editar_empleado, name='editar'),
    path('web/eliminar/<int:id>/', views.eliminar_empleado, name='eliminar'),

    # API
    path('api/trabajadores/', views.lista_empleados),
    path('api/trabajadores/<int:pk>/', views.detalle_empleado),
]