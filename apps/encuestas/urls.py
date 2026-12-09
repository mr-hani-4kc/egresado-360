
from django.urls import path

from . import views

app_name = 'encuestas'

urlpatterns = [
    path('', views.listar_encuestas, name='listar_encuestas'),

    path(
        '<int:encuesta_id>/responder/',
        views.responder_encuesta,
        name='responder_encuesta'
    ),

    path('administrar/', views.administrar_encuestas, name='administrar_encuestas'),
    path('administrar/crear/', views.crear_encuesta, name='crear_encuesta'),
    path('administrar/<int:encuesta_id>/editar/', views.editar_encuesta, name='editar_encuesta'),
    path('administrar/<int:encuesta_id>/preguntas/', views.gestionar_preguntas, name='gestionar_preguntas'),
    path(
        'administrar/pregunta/<int:pregunta_id>/opciones/',
        views.gestionar_opciones,
        name='gestionar_opciones'
    ),
    path(
        'administrar/<int:encuesta_id>/resultados/',
        views.resultados_encuesta,
        name='resultados_encuesta'
    ),
]
