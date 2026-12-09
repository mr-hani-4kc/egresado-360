
from django.urls import path
from . import views

app_name = 'empresas'

urlpatterns = [
    path('', views.listar_empresas, name='listar'),
    path('crear/', views.crear_empresa, name='crear'),
    path('editar/<int:empresa_id>/', views.editar_empresa, name='editar'),
    path('detalle/<int:empresa_id>/', views.detalle_empresa, name='detalle'),
    path('exportar-excel/', views.exportar_empresas_excel, name='exportar_excel'),
    
]
