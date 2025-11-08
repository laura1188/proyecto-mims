from django.db import models

# Create your models here.
# pedidos/models.py
from django.db import models
from inventario.models import Medicamento
from django.contrib.auth import get_user_model

Usuario = get_user_model()

class Pedido(models.Model):
    cliente = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=50, default="pendiente")  # pendiente, procesado, cancelado
    direccion_entrega = models.TextField(blank=True)
    observaciones = models.TextField(blank=True, null=True)

class DetallePedido(models.Model):
    pedido = models.ForeignKey(Pedido, related_name="detalles", on_delete=models.CASCADE)
    medicamento = models.ForeignKey(Medicamento, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1)
