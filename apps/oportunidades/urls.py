
from django.urls import path
from . import views

app_name = 'oportunidades'

urlpatterns = [
    path('', views.listar_oportunidades, name='listar'),
    path('crear/', views.crear_oportunidad, name='crear'),
    path('editar/<int:oportunidad_id>/', views.editar_oportunidad, name='editar'),
]
