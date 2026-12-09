from django.contrib import admin
from .models import PerfilUsuario


@admin.register(PerfilUsuario)
class PerfilUsuarioAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'egresado')
    search_fields = (
        'usuario__username',
        'usuario__email',
        'egresado__numero_documento',
        'egresado__nombres',
        'egresado__apellidos',
    )
    list_filter = ('usuario__is_staff',)