from django.urls import path
from .views import CrearPedidoView, ListaPedidosView, ActualizarPedidoView

urlpatterns = [
    path('', ListaPedidosView.as_view(), name='listar-pedidos'),
    path('crear/', CrearPedidoView.as_view(), name='crear-pedido'),
    path('<int:pk>/', ActualizarPedidoView.as_view(), name='actualizar-pedido'),
]