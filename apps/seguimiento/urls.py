
from django.urls import path
from . import views

app_name = 'seguimiento'

urlpatterns = [
    path('', views.listar_seguimientos, name='listar_seguimientos'),
    path('crear/', views.crear_seguimiento, name='crear_seguimiento'),

    path('experiencias/', views.listar_experiencias, name='listar_experiencias'),
    path('experiencias/crear/', views.crear_experiencia, name='crear_experiencia'),

    path('experiencias/<int:pk>/', views.ver_experiencia, name='ver_experiencia'),
    path('experiencias/<int:pk>/editar/', views.editar_experiencia, name='editar_experiencia'),
    path('experiencias/<int:pk>/eliminar/', views.eliminar_experiencia, name='eliminar_experiencia'),

]
