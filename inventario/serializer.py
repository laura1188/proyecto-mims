from rest_framework import serializers
from .models import Medicamento, Categoria, MovimientoInventario

# ==========================
# 🧩 SERIALIZER DE CATEGORÍA
# ==========================
class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'


# ==========================
# 💊 SERIALIZER DE MEDICAMENTO
# ==========================
class MedicamentoSerializer(serializers.ModelSerializer):
    categoria = CategoriaSerializer(read_only=True)  # Muestra detalle completo
    categoria_id = serializers.PrimaryKeyRelatedField(
        queryset=Categoria.objects.all(),
        source='categoria',
        write_only=True,
        required=False,          # ✅ YA NO ES OBLIGATORIO
        allow_null=True          # ✅ PERMITE NULL
    )

    class Meta:
        model = Medicamento
        fields = [
            'id',
            'nombre',
            'descripcion',
            'precio_venta',
            'stock_actual',
            'stock_minimo',
            'categoria',
            'categoria_id',
            'fecha_vencimiento',
            'estado',
            'imagen_url',
        ]


# ===================================
# 📦 SERIALIZER DE MOVIMIENTO INVENTARIO
# ===================================
class MovimientoInventarioSerializer(serializers.ModelSerializer):
    medicamento = MedicamentoSerializer(read_only=True)
    medicamento_id = serializers.PrimaryKeyRelatedField(
        queryset=Medicamento.objects.all(),
        source='medicamento',
        write_only=True,
        required=True
    )

    class Meta:
        model = MovimientoInventario
        fields = [
            'id',
            'tipo_movimiento',
            'cantidad',
            'fecha_movimiento',
            'medicamento',
            'medicamento_id',
        ]
