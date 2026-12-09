from django.db import models
from django.core.exceptions import ValidationError

class Seguimiento(models.Model):

    class MedioContacto(models.TextChoices):
        WHATSAPP = 'WHATSAPP', 'WhatsApp'
        LLAMADA = 'LLAMADA', 'Llamada telefónica'
        CORREO = 'CORREO', 'Correo electrónico'
        PRESENCIAL = 'PRESENCIAL', 'Presencial'
        ENTREVISTA = 'ENTREVISTA', 'Entrevista'

    class SituacionLaboral(models.TextChoices):
        EMPRESA = 'EMPRESA', 'Trabaja en una empresa'
        INDEPENDIENTE = 'INDEPENDIENTE', 'Trabaja de manera independiente'
        SIN_TRABAJO = 'SIN_TRABAJO', 'No trabaja actualmente'
        ESTUDIANDO = 'ESTUDIANDO', 'Continúa estudiando'

    class TipoContrato(models.TextChoices):
        INDEFINIDO = 'INDEFINIDO', 'Contrato indefinido'
        PLAZO_FIJO = 'PLAZO_FIJO', 'Contrato a plazo fijo'
        SERVICIOS = 'SERVICIOS', 'Contrato por servicios'
        PRACTICAS = 'PRACTICAS', 'Convenio de prácticas'
        SIN_CONTRATO = 'SIN_CONTRATO', 'Sin contrato'
        OTRO = 'OTRO', 'Otro'

    class EstadoContacto(models.TextChoices):
        PENDIENTE = 'PENDIENTE', 'Pendiente'
        CONTACTADO = 'CONTACTADO', 'Contactado'
        NO_RESPONDIO = 'NO_RESPONDIO', 'No respondió'
        NUEVO_CONTACTO = 'NUEVO_CONTACTO', 'Requiere nuevo contacto'

    egresado = models.ForeignKey(
        'egresados.Egresado',
        on_delete=models.PROTECT,
        related_name='seguimientos'
    )

    fecha_contacto = models.DateField()
    estado_contacto = models.CharField(
        max_length=20,
        choices=EstadoContacto.choices,
        default=EstadoContacto.PENDIENTE
    )

    medio_contacto = models.CharField(
        max_length=15,
        choices=MedioContacto.choices
    )

    situacion_laboral = models.CharField(
        max_length=20,
        choices=SituacionLaboral.choices
    )

    empresa = models.CharField(max_length=150, blank=True)
    actividad_independiente = models.CharField(
        max_length=200,
        blank=True
    )
    empresa_registrada = models.ForeignKey(
        'empresas.Empresa',
        on_delete=models.PROTECT,
        related_name='seguimientos',
        null=True,
        blank=True
    )
    cargo = models.CharField(max_length=120, blank=True)
    tipo_contrato = models.CharField(
        max_length=20,
        choices=TipoContrato.choices,
        blank=True
    )
    

    remuneracion_mensual = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )
    observaciones = models.TextField(blank=True)

    proxima_fecha = models.DateField(
        null=True,
        blank=True
    )

    fecha_registro = models.DateTimeField(auto_now_add=True)
    def clean(self):
        super().clean()

        if self.egresado_id and not self.egresado.activo:
            raise ValidationError({
                'egresado': 'No se pueden registrar seguimientos para egresados inactivos.'
            })

    class Meta:
        db_table = 'seguimientos'
        verbose_name = 'Seguimiento'
        verbose_name_plural = 'Seguimientos'
        ordering = ['-fecha_contacto']

    def __str__(self):
        return f'{self.egresado} - {self.fecha_contacto}'


class ExperienciaLaboral(models.Model):

    egresado = models.ForeignKey(
        'egresados.Egresado',
        on_delete=models.PROTECT,
        related_name='experiencias_laborales'
    )

    empresa = models.ForeignKey(
        'empresas.Empresa',
        on_delete=models.PROTECT,
        related_name='experiencias_laborales',
        null=True,
        blank=True
    )

    nombre_empresa = models.CharField(
        max_length=200,
        blank=True
    )

    cargo = models.CharField(max_length=120)

    relacionado_carrera = models.BooleanField(
        null=True,
        blank=True,
        verbose_name='¿El trabajo está relacionado con su carrera?'
    )

    tipo_contrato = models.CharField(
        max_length=20,
        choices=Seguimiento.TipoContrato.choices,
        blank=True
    )

    fecha_inicio = models.DateField()

    fecha_fin = models.DateField(
        null=True,
        blank=True
    )

    actualmente_trabaja = models.BooleanField(default=False)

    def clean(self):
        super().clean()

        if self.fecha_inicio and self.fecha_fin:
            if self.fecha_fin < self.fecha_inicio:
                raise ValidationError({
                    'fecha_fin': 'La fecha de finalización no puede ser anterior a la fecha de inicio.'
                })

        if self.actualmente_trabaja and self.fecha_fin:
            raise ValidationError({
                'fecha_fin': 'Si actualmente trabaja, no debe registrar una fecha de finalización.'
            })

    @property
    def dias_hasta_primer_empleo(self):
        fecha_egreso = self.egresado.fecha_egreso

        if not fecha_egreso:
            return None

        if self.fecha_inicio < fecha_egreso:
            return None

        return (self.fecha_inicio - fecha_egreso).days

    class Meta:
        db_table = 'experiencias_laborales'
        verbose_name = 'Experiencia laboral'
        verbose_name_plural = 'Experiencias laborales'
        ordering = ['-fecha_inicio']

    def __str__(self):
        return f'{self.egresado} - {self.cargo}'

