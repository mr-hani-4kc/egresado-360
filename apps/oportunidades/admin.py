from django.contrib import admin
from .models import Oportunidad


@admin.register(Oportunidad)
class OportunidadAdmin(admin.ModelAdmin):
    list_display = (
        'titulo',
        'tipo',
        'entidad',
        'fecha_publicacion',
        'fecha_cierre',
        'activa',
    )

    list_filter = ('tipo', 'activa')
    search_fields = ('titulo', 'entidad', 'descripcion')
    list_editable = ('activa',)
    ordering = ('-fecha_creacion',)