
from django.db import models
from .validators import validar_documento


class Egresado(models.Model):

    class TipoDocumento(models.TextChoices):
        DNI = 'DNI', 'DNI'
        CE = 'CE', 'Carné de Extranjería'
        PASAPORTE = 'PASAPORTE', 'Pasaporte'

    class Sexo(models.TextChoices):
        MASCULINO = 'M', 'Masculino'
        FEMENINO = 'F', 'Femenino'
        NO_ESPECIFICADO = 'N', 'Prefiero no especificar'

    # Identificación
    codigo_institucional = models.CharField(
        max_length=30,
        unique=True,
        null=True,
        blank=True
    )

    tipo_documento = models.CharField(
        max_length=12,
        choices=TipoDocumento.choices,
        default=TipoDocumento.DNI
    )

    numero_documento = models.CharField(
        max_length=20,
        unique=True
    )

    # Datos personales
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)

    sexo = models.CharField(
        max_length=1,
        choices=Sexo.choices,
        blank=True
    )

    fecha_nacimiento = models.DateField(
        null=True,
        blank=True
    )

    # Información de contacto
    correo_electronico = models.EmailField(
        max_length=150,
        blank=True
    )

    telefono = models.CharField(
        max_length=20,
        blank=True
    )

    direccion = models.CharField(
        max_length=250,
        blank=True
    )

    # Información académica
    promocion = models.ForeignKey(
        'programas.Promocion',
        on_delete=models.PROTECT,
        related_name='egresados',
        null=True,
        blank=True
    )
    fecha_egreso = models.DateField(
        null=True,
        blank=True
    )

    # Estado del registro
    activo = models.BooleanField(default=True)

    # Control del registro
    fecha_registro = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    def clean(self):
        super().clean()
        validar_documento(
            self.tipo_documento,
            self.numero_documento
        )
    @property
    def dias_hasta_primer_empleo(self):
        if not self.fecha_egreso:
            return None

        primera_experiencia = self.experiencias_laborales.filter(
            fecha_inicio__gte=self.fecha_egreso
        ).order_by('fecha_inicio').first()

        if not primera_experiencia:
            return None

        return (
            primera_experiencia.fecha_inicio - self.fecha_egreso
        ).days

    class Meta:
        db_table = 'egresados'
        verbose_name = 'Egresado'
        verbose_name_plural = 'Egresados'
        ordering = ['apellidos', 'nombres']

    def __str__(self):
        return f"{self.apellidos}, {self.nombres}"
