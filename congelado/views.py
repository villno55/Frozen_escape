from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import Accion, EstadoJugador
from .serializers import UsuarioSerializer, EstadoSerializer
import random


# 👤 Crear usuario
@api_view(['POST'])
@permission_classes([AllowAny])
def crear_usuario(request):
    ser = UsuarioSerializer(data=request.data)
    if ser.is_valid():
        ser.save()
        return Response(ser.data)
    return Response(ser.errors, status=400)


# 📊 Ver estado
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ver_estado(request):
    try:
        est = EstadoJugador.objects.get(usuario=request.user)
        return Response(EstadoSerializer(est).data)
    except EstadoJugador.DoesNotExist:
        return Response({"error": "Estado no encontrado"}, status=404)


# 📜 LISTAR ACCIONES (FIX IMPORTANTE)
@api_view(['GET'])
@permission_classes([AllowAny])
def listar_acciones(request):
    acciones = Accion.objects.all()
    return Response([
        {"id": a.id, "nombre": a.nombre}
        for a in acciones
    ])


# 🎮 Ejecutar acción
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def ejecutar_accion(request):
    accion_id = request.data.get('accion_id')

    if not accion_id:
        return Response({"error": "Debe enviar accion_id"}, status=400)

    try:
        est = EstadoJugador.objects.get(usuario=request.user)
        acc = Accion.objects.get(id=accion_id)
    except EstadoJugador.DoesNotExist:
        return Response({"error": "Estado no encontrado"}, status=404)
    except Accion.DoesNotExist:
        return Response({"error": "Acción inválida"}, status=404)

    # 🪵 uso de recursos
    if acc.nombre.lower() == "encender fuego":
        if est.recursos < 2:
            return Response({"error": "No tienes recursos suficientes"})
        est.recursos -= 2

    # impacto base
    est.temperatura += acc.impacto_temp
    est.energia += acc.impacto_ener

    # 🎲 random
    est.temperatura += random.randint(-3, 3)
    est.energia += random.randint(-3, 3)

    # 🌨️ eventos
    evento = None
    prob = random.randint(1, 100)

    if prob <= 25:
        evento = "Tormenta de nieve"
        est.temperatura -= 10
        est.energia -= 5

    elif prob <= 50:
        evento = "Día soleado"
        est.temperatura += 8

    elif prob <= 70:
        evento = "Encuentra recursos"
        est.recursos += 5

    elif prob <= 85:
        evento = "Viento helado"
        est.temperatura -= 6

    # ⏳ dificultad progresiva
    est.tiempo += 1
    est.temperatura -= int(est.tiempo * 0.3)

    # límites
    est.temperatura = max(0, min(est.temperatura, 100))
    est.energia = max(0, min(est.energia, 100))

    # 💀 game over
    if est.temperatura == 0 or est.energia == 0:
        est.save()
        return Response({
            "mensaje": "GAME OVER",
            "evento": evento,
            "estado": EstadoSerializer(est).data
        })

    est.save()

    return Response({
        "evento": evento,
        "estado": EstadoSerializer(est).data
    })


# 🏆 Ranking
@api_view(['GET'])
@permission_classes([AllowAny])
def ranking(request):
    jugadores = EstadoJugador.objects.all().order_by('-tiempo', '-recursos')[:10]
    return Response(EstadoSerializer(jugadores, many=True).data)
