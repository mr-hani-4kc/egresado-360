from django.contrib import admin
from .models import Egresado

@admin.action(description="Desactivar egresados seleccionados")
def desactivar_egresados(modeladmin, request, queryset):
    queryset.update(activo=False)


@admin.action(description="Activar egresados seleccionados")
def activar_egresados(modeladmin, request, queryset):
    queryset.update(activo=True)

@admin.register(Egresado)
class EgresadoAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'codigo_institucional',
        'tipo_documento',
        'numero_documento',
        'nombres',
        'apellidos',
        'sexo',
        'correo_electronico',
        'telefono',
        'promocion',
        'tiempo_insercion',
        'activo',
    )

    search_fields = (
        'codigo_institucional',
        'numero_documento',
        'nombres',
        'apellidos',
        'correo_electronico',
    )

    list_filter = (
        'tipo_documento',
        'sexo',
        'promocion',
        'activo',
    )

    list_per_page = 20
    @admin.display(description='Días hasta primer empleo')
    def tiempo_insercion(self, obj):
        dias = obj.dias_hasta_primer_empleo

        if dias is None:
            return 'Sin información'

        return f'{dias} días'
    actions = [activar_egresados, desactivar_egresados]