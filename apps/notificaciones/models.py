
from django.db import models
from django.contrib.auth.models import User


class Notificacion(models.Model):

    class TipoNotificacion(models.TextChoices):
        OPORTUNIDAD = 'OPORTUNIDAD', 'Oportunidad laboral'
        ENCUESTA = 'ENCUESTA', 'Encuesta'
        COMUNICADO = 'COMUNICADO', 'Comunicado'

    destinatario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='notificaciones'
    )

    titulo = models.CharField(max_length=150)

    mensaje = models.TextField()

    tipo = models.CharField(
        max_length=20,
        choices=TipoNotificacion.choices,
        default=TipoNotificacion.COMUNICADO
    )

    leida = models.BooleanField(default=False)

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'notificaciones'
        verbose_name = 'Notificación'
        verbose_name_plural = 'Notificaciones'
        ordering = ['-fecha_creacion']

    def __str__(self):
        return self.titulo
