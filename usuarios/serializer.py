# usuarios/serializers.py
from rest_framework import serializers
from django.contrib.auth import get_user_model

Usuario = get_user_model()

class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = [
            "id",
            "username",
            "email",
            "password",
            "nombre_completo",
            "telefono",
            "direccion",
            "rol",
            "num_doc",
        ]
        extra_kwargs = {
            "password": {"write_only": True}
        }

    def create(self, validated_data):
        usuario = Usuario(**validated_data)
        usuario.set_password(validated_data["password"])
        usuario.save()
        return usuario
