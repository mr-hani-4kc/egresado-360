
from django.urls import path
from . import views

app_name = 'notificaciones'

urlpatterns = [
    path('', views.listar_notificaciones, name='listar_notificaciones'),
    path('<int:pk>/leida/', views.marcar_leida, name='marcar_leida'),
    path('crear/', views.crear_notificacion, name='crear_notificacion'),
]
