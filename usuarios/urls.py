from django.urls import path
from .views import (
    RegistroUsuarioView,
    LoginUsuarioView,
    UsuarioListView,
    perfil_usuario,
    solicitar_recuperacion,
    cambiar_contrasena
)

urlpatterns = [
    path("registro/", RegistroUsuarioView.as_view(), name="registro_usuario"),
    path("login/", LoginUsuarioView.as_view(), name="login_usuario"),
    path("perfil/", perfil_usuario, name="perfil_usuario"),
    path("", UsuarioListView.as_view(), name="usuarios_lista"),
    path("recuperar/", solicitar_recuperacion, name="solicitar_recuperacion"),
    path("cambiar-contrasena/", cambiar_contrasena, name="cambiar_contrasena"),
]
