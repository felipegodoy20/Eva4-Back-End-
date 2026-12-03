from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from django.views.decorators.http import require_POST
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import Empleado
from .forms import EmpleadoForm
from .serializers import EmpleadoSerializer
from .permissions import PermisosEmpleado
# Create your views here.

# Front end con JWT 

def index(request):
    return render(request, 'empleadosApp/index.html')


# CRUD con templates de Django 

@login_required
@permission_required('empleadosApp.view_empleado', raise_exception=True)
def listar_empleados(request):
    empleados = Empleado.objects.all()
    return render(request, 'empleadosApp/empleado_list.html', {'empleados': empleados})


@login_required
@permission_required('empleadosApp.add_empleado', raise_exception=True)
def agregar_empleado(request):
    form = EmpleadoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('trabajadores:empleados')
    return render(request, 'empleadosApp/empleado_form.html',
                  {'form': form, 'titulo': 'Agregar Trabajador'})


@login_required
@permission_required('empleadosApp.change_empleado', raise_exception=True)
def editar_empleado(request, id):
    empleado = get_object_or_404(Empleado, id=id)
    form = EmpleadoForm(request.POST or None, instance=empleado)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('trabajadores:empleados')
    return render(request, 'empleadosApp/empleado_form.html',
                  {'form': form, 'titulo': 'Editar Trabajador'})


@login_required
@permission_required('empleadosApp.delete_empleado', raise_exception=True)
@require_POST
def eliminar_empleado(request, id):
    get_object_or_404(Empleado, id=id).delete()
    return redirect('trabajadores:empleados')


# API REST (JWT) 

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated, PermisosEmpleado])
def lista_empleados(request):
    if request.method == 'GET':
        empleados = Empleado.objects.all()
        serializer = EmpleadoSerializer(empleados, many=True)
        return Response(serializer.data)

    serializer = EmpleadoSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated, PermisosEmpleado])
def detalle_empleado(request, pk):
    try:
        empleado = Empleado.objects.get(pk=pk)
    except Empleado.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        return Response(EmpleadoSerializer(empleado).data)

    if request.method in ('PUT', 'PATCH'):
        serializer = EmpleadoSerializer(
            empleado, data=request.data, partial=(request.method == 'PATCH')
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    empleado.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)