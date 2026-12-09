
from django.db import models
from django.contrib.auth.models import User


class PerfilUsuario(models.Model):

    usuario = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='perfil'
    )

    egresado = models.OneToOneField(
        'egresados.Egresado',
        on_delete=models.PROTECT,
        related_name='perfil_usuario',
        null=True,
        blank=True
    )

    class Meta:
        db_table = 'perfiles_usuario'
        verbose_name = 'Perfil de usuario'
        verbose_name_plural = 'Perfiles de usuarios'

    def __str__(self):
        return self.usuario.username
