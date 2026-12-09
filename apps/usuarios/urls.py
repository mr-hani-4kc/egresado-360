
from django.urls import path
from . import views

app_name = 'usuarios'

urlpatterns = [
    path(
        'dashboard/',
        views.dashboard_egresado,
        name='dashboard_egresado'
    ),

    path(
        'gestion/',
        views.listar_usuarios,
        name='listar_usuarios'
    ),

    path(
        'gestion/crear/',
        views.crear_usuario,
        name='crear_usuario'
    ),

    path(
        'gestion/<int:pk>/editar/',
        views.editar_usuario,
        name='editar_usuario'
    ),
]
