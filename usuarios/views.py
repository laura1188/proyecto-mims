import random
import uuid
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.decorators import api_view, permission_classes
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Usuario
from .serializer import UsuarioSerializer


# =========================
# Registro de usuario
# =========================
class RegistroUsuarioView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = UsuarioSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Usuario registrado correctamente"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# =========================
# Login de usuario
# =========================
class LoginUsuarioView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        usuario = authenticate(username=username, password=password)

        if usuario:
            refresh = RefreshToken.for_user(usuario)
            return Response({
                "usuario": {
                    "username": usuario.username,
                    "nombre_completo": usuario.nombre_completo,
                    "email": usuario.email,
                    "rol": usuario.rol,
                },
                "token": str(refresh.access_token),
                "refresh": str(refresh)
            })
        return Response({"error": "Usuario o contraseña incorrectos"}, status=status.HTTP_401_UNAUTHORIZED)


# =========================
# Perfil del usuario logueado
# =========================
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def perfil_usuario(request):
    usuario = request.user
    return Response({
        "username": usuario.username,
        "email": usuario.email,
        "rol": usuario.rol,
        "nombre_completo": usuario.nombre_completo,
        "telefono": usuario.telefono,
        "direccion": usuario.direccion,
    })


# =========================
# Listado de usuarios
# =========================
class UsuarioListView(generics.ListAPIView):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# =========================
# Recuperación de contraseña
# =========================

# 1️⃣ Solicitar código de recuperación
@api_view(["POST"])
@permission_classes([AllowAny])
def solicitar_recuperacion(request):
    email = request.data.get("email")

    if not email:
        return Response({"error": "Debes ingresar un correo electrónico válido."}, status=400)

    try:
        usuario = Usuario.objects.get(email=email)
    except Usuario.DoesNotExist:
        return Response({"error": "No existe una cuenta registrada con ese correo."}, status=404)

    # Generar código único
    codigo = str(uuid.uuid4())[:8]
    usuario.cod_recuperacion = codigo
    usuario.save(update_fields=['cod_recuperacion'])

    # Enviar correo
    asunto = "🔐 Recuperación de contraseña - Droguería MIMS"
    mensaje = f"""
    Hola {usuario.username},

    Has solicitado recuperar tu contraseña.
    Tu código de verificación es: {codigo}

    Si no realizaste esta solicitud, ignora este mensaje.

    Droguería MIMS 💊
    """

    send_mail(
        subject=asunto,
        message=mensaje,
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[email],
        fail_silently=False,
    )

    return Response({"mensaje": "Correo de recuperación enviado correctamente."}, status=200)


# 2️⃣ Cambiar contraseña usando el código
@api_view(["POST"])
@permission_classes([AllowAny])
def cambiar_contrasena(request):
    email = request.data.get("email")
    codigo = request.data.get("codigo")
    nueva_contrasena = request.data.get("nueva_contrasena")
    confirmar_contrasena = request.data.get("confirmar_contrasena")

    # ======================
    # Validar campos
    # ======================
    if not all([email, codigo, nueva_contrasena, confirmar_contrasena]):
        return Response({"error": "Faltan datos."}, status=400)

    # Validar que coincidan
    if nueva_contrasena != confirmar_contrasena:
        return Response({"error": "Las contraseñas no coinciden."}, status=400)

    # Validación de seguridad mínima
    if len(nueva_contrasena) < 8:
        return Response({"error": "La contraseña debe tener mínimo 8 caracteres."}, status=400)

    if not any(c.isupper() for c in nueva_contrasena):
        return Response({"error": "La contraseña debe incluir al menos una mayúscula."}, status=400)

    if not any(c.isdigit() for c in nueva_contrasena):
        return Response({"error": "La contraseña debe incluir al menos un número."}, status=400)

    # ======================
    # Validar código
    # ======================
    try:
        usuario = Usuario.objects.get(email=email, cod_recuperacion=codigo)
    except Usuario.DoesNotExist:
        return Response({"error": "Código o correo incorrecto."}, status=400)

    # ======================
    # Cambiar contraseña
    # ======================
    usuario.set_password(nueva_contrasena)
    usuario.cod_recuperacion = None  # invalidar el código
    usuario.save()

    return Response({"mensaje": "Contraseña cambiada correctamente."}, status=200)
