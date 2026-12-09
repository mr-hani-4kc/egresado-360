from django.contrib import admin
from .models import Empresa


@admin.register(Empresa)
class EmpresaAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'ruc',
        'razon_social',
        'sector_economico',
        'direccion',
        'estado',
    )

    search_fields = (
        'ruc',
        'razon_social',
        'sector_economico',
    )

    list_filter = (
        'sector_economico',
        'estado',
    )

    list_per_page = 20