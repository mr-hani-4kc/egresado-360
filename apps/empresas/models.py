from django.db import models
from django.core.validators import RegexValidator

class Empresa(models.Model):

    ruc = models.CharField(
        max_length=11,
        unique=True,
        validators=[
            RegexValidator(
                regex=r'^\d{11}$',
                message='El RUC debe contener exactamente 11 dígitos.'
            )
        ]
    )

    razon_social = models.CharField(
        max_length=200
    )

    sector_economico = models.CharField(
        max_length=100,
        blank=True
    )

    direccion = models.CharField(
        max_length=250,
        blank=True
    )

    estado = models.BooleanField(default=True)

    fecha_registro = models.DateTimeField(auto_now_add=True)

    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'empresas'
        verbose_name = 'Empresa'
        verbose_name_plural = 'Empresas'
        ordering = ['razon_social']

    def __str__(self):
        return self.razon_social
