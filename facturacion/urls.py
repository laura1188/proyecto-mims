from django.urls import path
from .views import (
    RegistrarFacturaView,
    FacturaListView,
    DetalleFacturaListView,
    HistorialFacturasView,
    MisFacturasView,
)

urlpatterns = [
    path("registrar/", RegistrarFacturaView.as_view(), name="registrar_factura"),
    path("listar/", FacturaListView.as_view(), name="listar_facturas"),
    path("detalles/", DetalleFacturaListView.as_view(), name="listar_detalles"),
    path("historial/", HistorialFacturasView.as_view(), name="historial_facturas"),
    path("mis-facturas/", MisFacturasView.as_view(), name="mis_facturas"),
]
