from django.db import models
from django.contrib.auth.models import User

class Accion(models.Model):
    nombre = models.CharField(max_length=100)
    impacto_temp = models.IntegerField()
    impacto_ener = models.IntegerField()

    def __str__(self):
        return self.nombre


class EstadoJugador(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    temperatura = models.IntegerField(default=50)
    energia = models.IntegerField(default=50)
    recursos = models.IntegerField(default=10)
    tiempo = models.IntegerField(default=0)

    def __str__(self):
        return f"Estado de {self.usuario.username}"