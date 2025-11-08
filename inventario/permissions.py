from rest_framework.permissions import BasePermission

class EsEmpleadoOPermisoAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.rol in ["empleado", "administrador"]
