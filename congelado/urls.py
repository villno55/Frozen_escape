from django.urls import path
from . import views

urlpatterns = [
    path('usuario/', views.crear_usuario),
    path('estado/', views.ver_estado),
    path('acciones/', views.listar_acciones),
    path('accion/', views.ejecutar_accion),
    path('ranking/', views.ranking),
]