# facturacion/serializer.py
from rest_framework import serializers
from .models import Factura, DetalleFactura
from usuarios.models import Usuario
from inventario.models import Medicamento

class FacturaSerializer(serializers.ModelSerializer):
    cliente = serializers.StringRelatedField()

    class Meta:
        model = Factura
        fields = '__all__'


class DetalleFacturaSerializer(serializers.ModelSerializer):
    factura = FacturaSerializer(read_only=True)
    factura_id = serializers.PrimaryKeyRelatedField(
        queryset=Factura.objects.all(),
        source='factura',
        write_only=True
    )
    medicamento = serializers.StringRelatedField()
    medicamento_id = serializers.PrimaryKeyRelatedField(
        queryset=Medicamento.objects.all(),
        source='medicamento',
        write_only=True
    )

    class Meta:
        model = DetalleFactura
        fields = [
            'id',
            'factura',
            'factura_id',
            'medicamento',
            'medicamento_id',
            'cantidad',
            'precio_unitario',
            'subtotal'
        ]

