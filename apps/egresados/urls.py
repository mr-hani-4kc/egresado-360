from django.urls import path
from . import views

app_name = 'egresados'

urlpatterns = [
    path('', views.listar_egresados, name='listar'),
    path('crear/', views.crear_egresado, name='crear'),
    path('editar/<int:egresado_id>/', views.editar_egresado, name='editar'),
    path('exportar/todos/', views.exportar_todos_egresados, name='exportar_todos'),
    path('exportar/filtrados/', views.exportar_egresados_filtrados, name='exportar_filtrados'),
    path('detalle/<int:egresado_id>/', views.detalle_egresado, name='detalle'),
]