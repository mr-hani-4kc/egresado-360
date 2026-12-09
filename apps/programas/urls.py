
from django.urls import path
from . import views

app_name = 'programas'

urlpatterns = [
    path('', views.listar_programas, name='listar_programas'),
    path('crear/', views.crear_programa, name='crear_programa'),
    path('editar/<int:pk>/', views.editar_programa, name='editar_programa'),

    path('promociones/crear/', views.crear_promocion, name='crear_promocion'),
    path('promociones/editar/<int:pk>/', views.editar_promocion, name='editar_promocion'),
]
