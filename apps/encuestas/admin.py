
from django.contrib import admin
from .models import Encuesta, Pregunta, Respuesta, ParticipacionEncuesta
from .models import (
    Encuesta,
    Pregunta,
    OpcionPregunta,
    ParticipacionEncuesta,
    Respuesta
)


@admin.register(Encuesta)
class EncuestaAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'titulo',
        'fecha_inicio',
        'fecha_fin',
        'activa',
        'fecha_creacion',
    )
    search_fields = ('titulo', 'descripcion')
    list_filter = ('activa', 'fecha_inicio')
    list_per_page = 20


@admin.register(Pregunta)
class PreguntaAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'encuesta',
        'enunciado',
        'tipo',
        'obligatoria',
        'orden',
    )
    search_fields = ('enunciado', 'encuesta__titulo')
    list_filter = ('tipo', 'obligatoria')
    list_per_page = 20


@admin.register(ParticipacionEncuesta)
class ParticipacionEncuestaAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'encuesta',
        'egresado',
        'fecha_inicio',
        'fecha_finalizacion',
        'estado_participacion',
    )
    search_fields = (
        'encuesta__titulo',
        'egresado__nombres',
        'egresado__apellidos',
        'egresado__numero_documento',
    )
    list_per_page = 20
    @admin.display(description='Estado')
    def estado_participacion(self, obj):
        return 'Finalizada' if obj.fecha_finalizacion else 'Pendiente'


@admin.register(Respuesta)
class RespuestaAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'mostrar_egresado',
        'pregunta',
        'fecha_respuesta',
    )

    search_fields = (
        'participacion__egresado__nombres',
        'participacion__egresado__apellidos',
        'participacion__egresado__numero_documento',
        'pregunta__enunciado',
    )

    list_filter = ('fecha_respuesta',)
    list_per_page = 20

    @admin.display(description='Egresado')
    def mostrar_egresado(self, obj):
        return obj.participacion.egresado if obj.participacion else 'Sin participación'

@admin.register(OpcionPregunta)
class OpcionPreguntaAdmin(admin.ModelAdmin):
    list_display = ('id', 'pregunta', 'texto', 'orden')
    list_filter = ('pregunta__encuesta',)
    search_fields = ('texto', 'pregunta__enunciado')
    ordering = ('pregunta', 'orden')