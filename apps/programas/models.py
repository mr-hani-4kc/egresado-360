from django.db import models


class Programa(models.Model):
    nombre = models.CharField(max_length=150, unique=True)
    descripcion = models.TextField(blank=True)
    estado = models.BooleanField(default=True)

    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'programas'
        verbose_name = 'Programa de estudio'
        verbose_name_plural = 'Programas de estudio'
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Promocion(models.Model):
    programa = models.ForeignKey(
        Programa,
        on_delete=models.PROTECT,
        related_name='promociones'
    )
    anio_ingreso = models.PositiveSmallIntegerField()
    anio_egreso = models.PositiveSmallIntegerField()

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'promociones'
        verbose_name = 'Promoción'
        verbose_name_plural = 'Promociones'
        ordering = ['-anio_egreso']
        constraints = [
            models.UniqueConstraint(
                fields=['programa', 'anio_ingreso', 'anio_egreso'],
                name='unique_promocion_programa_periodo'
            )
        ]

    def __str__(self):
        return f'{self.programa} - {self.anio_ingreso}/{self.anio_egreso}'

