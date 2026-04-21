from rest_framework import serializers
from django.contrib.auth.models import User
from .models import EstadoJugador

class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, data):
        user = User.objects.create_user(**data)
        EstadoJugador.objects.create(usuario=user)
        return user


class EstadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstadoJugador
        fields = '__all__'