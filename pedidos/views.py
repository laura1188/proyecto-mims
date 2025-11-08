from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Pedido, DetallePedido
from .serializers import PedidoSerializer


# Crear pedido con detalles
class CrearPedidoView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def post(self, request):
        serializer = PedidoSerializer(data=request.data)

        if serializer.is_valid():
            pedido = serializer.save()

            # Si vienen detalles, crearlos
            detalles_data = request.data.get("detalles_data", [])
            if detalles_data:
                for d in detalles_data:
                    DetallePedido.objects.create(
                        pedido=pedido,
                        medicamento_id=d.get("medicamento"),
                        cantidad=d.get("cantidad", 1)
                    )

            return Response(PedidoSerializer(pedido).data, status=201)

        return Response(serializer.errors, status=400)


# Listar pedidos (con sus detalles incluidos)
class ListaPedidosView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request):
        pedidos = Pedido.objects.all().order_by("-fecha_creacion")
        serializer = PedidoSerializer(pedidos, many=True)
        return Response(serializer.data)


# Versión genérica (opcional)
class PedidoListAPIView(generics.ListAPIView):
    queryset = Pedido.objects.all().order_by("-fecha_creacion")
    serializer_class = PedidoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# Actualizar pedido + detalles
class ActualizarPedidoView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def put(self, request, pk):
        try:
            pedido = Pedido.objects.get(pk=pk)
        except Pedido.DoesNotExist:
            return Response({"error": "Pedido no encontrado"}, status=404)

        serializer = PedidoSerializer(pedido, data=request.data, partial=True)

        if serializer.is_valid():
            pedido = serializer.save()

            detalles_data = request.data.get("detalles_data", None)

            if detalles_data is not None:
                # Borrar detalles anteriores
                pedido.detalles.all().delete()

                # Crear detalles nuevos
                for d in detalles_data:
                    DetallePedido.objects.create(
                        pedido=pedido,
                        medicamento_id=d.get("medicamento"),
                        cantidad=d.get("cantidad", 1)
                    )

            return Response(PedidoSerializer(pedido).data, status=200)

        return Response(serializer.errors, status=400)
