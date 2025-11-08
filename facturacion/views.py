from django.http import HttpResponse
from rest_framework import generics, permissions, status, serializers
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Factura, DetalleFactura, Medicamento, Usuario
from .serializers import FacturaSerializer, DetalleFacturaSerializer



# ===============================
# 📦 Serializador extendido
# ===============================
class FacturaSerializer(serializers.ModelSerializer):
    cliente = serializers.StringRelatedField()
    detalles = DetalleFacturaSerializer(many=True, read_only=True)

    class Meta:
        model = Factura
        fields = '__all__'


# ===============================
# 🧾 Registrar Factura (solo empleados)
# ===============================
class RegistrarFacturaView(APIView):
    def post(self, request):
        data = request.data

        try:
            # Obtener cliente
            cliente_id = data.get("cliente")
            cliente = Usuario.objects.get(id=cliente_id)

            # Crear factura
            factura = Factura.objects.create(
                cliente=cliente,
                metodo_pago=data.get("metodo_pago", "efectivo"),
                direccion_entrega=data.get("direccion_entrega", ""),
                observaciones=data.get("observaciones", ""),
                total=data.get("total", 0)
            )

            # Crear detalles
            detalles = data.get("detalles", [])
            for d in detalles:
                medicamento_id = d.get("medicamento")
                medicamento = Medicamento.objects.get(id=medicamento_id)
                DetalleFactura.objects.create(
                    factura=factura,
                    medicamento=medicamento,
                    cantidad=d.get("cantidad", 1),
                    precio_unitario=d.get("precio_unitario", 0),
                    subtotal=d.get("subtotal", 0)
                )

            return Response({"mensaje": "Factura registrada correctamente"}, status=status.HTTP_201_CREATED)

        except Usuario.DoesNotExist:
            return Response({"error": "Cliente no encontrado"}, status=status.HTTP_400_BAD_REQUEST)
        except Medicamento.DoesNotExist:
            return Response({"error": "Medicamento no encontrado"}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# ===============================
# 📋 Listar todas las facturas
# ===============================
class FacturaListView(generics.ListCreateAPIView):
    queryset = Factura.objects.all().order_by('-fecha_emision')
    serializer_class = FacturaSerializer
    permission_classes = [permissions.IsAuthenticated]


# ===============================
# 💊 Listar Detalles
# ===============================
class DetalleFacturaListView(generics.ListCreateAPIView):
    queryset = DetalleFactura.objects.all()
    serializer_class = DetalleFacturaSerializer
    permission_classes = [permissions.IsAuthenticated]


# ===============================
# 🧍 Historial del Cliente autenticado
# ===============================
class HistorialFacturasView(generics.ListAPIView):
    serializer_class = FacturaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Factura.objects.filter(cliente=self.request.user).order_by('-fecha_emision')


# ===============================
# 👨‍💼 Facturas del Empleado / Admin / Cliente
# ===============================
class MisFacturasView(generics.ListAPIView):
    serializer_class = FacturaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        # Si es empleado, mostrar solo las que él registró
        if user.rol == "empleado":
            return Factura.objects.all().order_by('-fecha_emision')

        # Si es administrador, puede ver todas
        elif user.rol == "administrador":
            return Factura.objects.all().order_by('-fecha_emision')

        # Si es cliente, solo ve las suyas
        elif user.rol == "cliente":
            return Factura.objects.filter(cliente=user).order_by('-fecha_emision')

        return Factura.objects.none()
