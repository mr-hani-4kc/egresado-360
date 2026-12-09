from django.contrib import admin
from .models import Seguimiento, ExperienciaLaboral

@admin.register(Seguimiento)
class SeguimientoAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'egresado',
        'fecha_contacto',
        'estado_contacto',
        'medio_contacto',
        'situacion_laboral',
        'empresa',
        'empresa_registrada',
        'actividad_independiente',
        'cargo',
        'tipo_contrato',
        'remuneracion_mensual',
        'proxima_fecha',
    )

    search_fields = (
        'egresado__nombres',
        'egresado__apellidos',
        'egresado__numero_documento',
        'empresa',
        'empresa_registrada__razon_social',
        'cargo',
        'observaciones',
    )

    list_filter = (
        'estado_contacto',
        'medio_contacto',
        'situacion_laboral',
        'fecha_contacto',
    )

    date_hierarchy = 'fecha_contacto'
    list_per_page = 20

@admin.register(ExperienciaLaboral)
class ExperienciaLaboralAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'egresado',
        'nombre_empresa',
        'empresa',
        'cargo',
        'fecha_inicio',
        'fecha_fin',
        'actualmente_trabaja',
    )

    search_fields = (
        'egresado__nombres',
        'egresado__apellidos',
        'egresado__numero_documento',
        'nombre_empresa',
        'cargo',
    )

    list_filter = (
        'actualmente_trabaja',
        'tipo_contrato',
    )

    list_per_page = 20