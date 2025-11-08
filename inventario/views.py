from django.shortcuts import render
from rest_framework import generics, permissions
from rest_framework.response import Response

from .models import Medicamento
from .serializer import MedicamentoSerializer
from .permissions import EsEmpleadoOPermisoAdmin


# ✅ LISTAR MEDICAMENTOS (empleados o admin)
class MedicamentoListView(generics.ListAPIView):
    queryset = Medicamento.objects.filter(estado=True)
    serializer_class = MedicamentoSerializer
    permission_classes = [permissions.IsAuthenticated]


# ✅ CREAR MEDICAMENTO (empleado/admin)
class MedicamentoCreateView(generics.CreateAPIView):
    queryset = Medicamento.objects.all()
    serializer_class = MedicamentoSerializer
    permission_classes = [EsEmpleadoOPermisoAdmin]


# ✅ DETALLE / EDITAR / ELIMINAR (solo empleado/admin)
class MedicamentoDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Medicamento.objects.all()
    serializer_class = MedicamentoSerializer
    permission_classes = [EsEmpleadoOPermisoAdmin]


# ✅ API pública para catálogo (sin login)
class MedicamentoListPublicAPIView(generics.ListAPIView):
    queryset = Medicamento.objects.filter(estado=True)
    serializer_class = MedicamentoSerializer
    permission_classes = [permissions.AllowAny]
