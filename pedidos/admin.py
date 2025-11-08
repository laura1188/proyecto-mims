# pedidos/admin.py
from django.contrib import admin
from .models import Pedido, DetallePedido

# Inline para DetallePedido dentro del Pedido
class DetallePedidoInline(admin.TabularInline):
    model = DetallePedido
    extra = 1  # Formularios extra para agregar
    # No hacemos readonly, así se puede CRUD completo desde el pedido
    # Puedes permitir eliminar detalles también (por defecto está permitido)
    can_delete = True

# Admin del Pedido con CRUD completo
@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'fecha_creacion', 'estado', 'direccion_entrega')
    list_filter = ('estado', 'fecha_creacion')
    search_fields = ('cliente__username', 'direccion_entrega', 'observaciones')
    inlines = [DetallePedidoInline]  # Permite crear y editar detalles desde aquí

    # Permitir editar todos los campos, incluso fecha y estado
    # Por defecto, Django permite CRUD completo, así que no es necesario poner más
    ordering = ('-fecha_creacion',)

# Admin independiente de DetallePedido (opcional, si quieres CRUD directo)
@admin.register(DetallePedido)
class DetallePedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'pedido', 'medicamento', 'cantidad')
    search_fields = ('pedido__cliente__username', 'medicamento__nombre')
    list_filter = ('pedido__estado',)
