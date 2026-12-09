from django.contrib import admin
from .models import Programa, Promocion


@admin.register(Programa)
class ProgramaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'estado')
    search_fields = ('nombre',)
    list_filter = ('estado',)


@admin.register(Promocion)
class PromocionAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'programa',
        'anio_ingreso',
        'anio_egreso'
    )
    list_filter = ('programa', 'anio_egreso')
