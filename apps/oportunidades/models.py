from django.db import models


class Oportunidad(models.Model):

    class TipoOportunidad(models.TextChoices):
        LABORAL = 'LABORAL', 'Oferta laboral'
        CAPACITACION = 'CAPACITACION', 'Capacitación'
        CONVOCATORIA = 'CONVOCATORIA', 'Convocatoria'

    titulo = models.CharField(max_length=200)

    tipo = models.CharField(
        max_length=20,
        choices=TipoOportunidad.choices
    )

    descripcion = models.TextField()

    entidad = models.CharField(
        max_length=200,
        verbose_name='Empresa o institución'
    )

    requisitos = models.TextField(
        blank=True,
        null=True
    )

    modalidad = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    ubicacion = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    fecha_publicacion = models.DateField()

    fecha_cierre = models.DateField(
        blank=True,
        null=True
    )

    enlace_postulacion = models.URLField(
        blank=True,
        null=True
    )

    contacto = models.CharField(
        max_length=150,
        blank=True,
        null=True
    )

    activa = models.BooleanField(default=True)

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'oportunidades'
        verbose_name = 'Oportunidad'
        verbose_name_plural = 'Oportunidades'
        ordering = ['-fecha_creacion']

    def __str__(self):
        return self.titulo
