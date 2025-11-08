# pedidos/serializers.py
from rest_framework import serializers
from .models import Pedido, DetallePedido
from inventario.models import Medicamento


class DetallePedidoSerializer(serializers.ModelSerializer):
    medicamento_nombre = serializers.CharField(source="medicamento.nombre", read_only=True)

    class Meta:
        model = DetallePedido
        fields = ["id", "medicamento", "medicamento_nombre", "cantidad"]

class PedidoSerializer(serializers.ModelSerializer):
    detalles = DetallePedidoSerializer(many=True, read_only=True)

    # Para enviar detalles desde PUT o POST
    detalles_data = DetallePedidoSerializer(many=True, write_only=True, required=False)

    cliente = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Pedido
        fields = [
            "id",
            "cliente",
            "fecha_creacion",
            "estado",
            "direccion_entrega",
            "observaciones",
            "detalles",
            "detalles_data",
        ]
        read_only_fields = ["id", "fecha_creacion"]

    def update(self, instance, validated_data):
        detalles_data = validated_data.pop("detalles_data", None)

        instance.estado = validated_data.get("estado", instance.estado)
        instance.direccion_entrega = validated_data.get("direccion_entrega", instance.direccion_entrega)
        instance.observaciones = validated_data.get("observaciones", instance.observaciones)
        instance.save()

        if detalles_data:
            instance.detalles.all().delete()
            for d in detalles_data:
                DetallePedido.objects.create(
                    pedido=instance,
                    medicamento=d["medicamento"],
                    cantidad=d["cantidad"]
                )

        return instance

