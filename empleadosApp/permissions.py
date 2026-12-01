from rest_framework.permissions import BasePermission

ACCIONES = {
    'GET': 'view', 'HEAD': 'view', 'OPTIONS': 'view',
    'POST': 'add', 'PUT': 'change', 'PATCH': 'change', 'DELETE': 'delete',
}

class PermisosEmpleado(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        return user.has_perm(f"empleadosApp.{ACCIONES[request.method]}_empleado")