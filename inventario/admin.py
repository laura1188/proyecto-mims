from django.contrib import admin

# Register your models here.
# inventario/admin.py
from django.contrib import admin
from .models import Categoria, Medicamento, MovimientoInventario

# =========================
# Categoria
# =========================
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'descripcion')
    search_fields = ('nombre', 'descripcion')

# =========================
# Inline para Movimientos de Inventario en Medicamento
# =========================
class MovimientoInventarioInline(admin.TabularInline):
    model = MovimientoInventario
    extra = 1
    readonly_fields = ('fecha',)
    can_delete = True

# =========================
# Medicamento con CRUD completo
# =========================
@admin.register(Medicamento)
class MedicamentoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'precio_venta', 'stock_actual', 'stock_minimo', 'estado', 'esta_vencido', 'verificar_stock')
    list_filter = ('categoria', 'estado')
    search_fields = ('nombre', 'descripcion')
    inlines = [MovimientoInventarioInline]
    readonly_fields = ('verificar_stock', 'esta_vencido')  # campos calculados
    ordering = ('nombre',)

# =========================
# MovimientoInventario independiente (CRUD completo)
# =========================
@admin.register(MovimientoInventario)
class MovimientoInventarioAdmin(admin.ModelAdmin):
    list_display = ('id', 'medicamento', 'tipo', 'cantidad', 'fecha', 'usuario', 'observacion')
    list_filter = ('tipo', 'fecha', 'usuario')
    search_fields = ('medicamento__nombre', 'usuario__username', 'observacion')
    readonly_fields = ('fecha',)  # opcional: no cambiar la fecha manualmente
