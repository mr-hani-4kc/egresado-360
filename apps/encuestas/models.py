from django.db import models


class Encuesta(models.Model):

    titulo = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)

    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()

    activa = models.BooleanField(default=True)

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'encuestas'
        verbose_name = 'Encuesta'
        verbose_name_plural = 'Encuestas'
        ordering = ['-fecha_creacion']

    def __str__(self):
        return self.titulo

class ParticipacionEncuesta(models.Model):

    encuesta = models.ForeignKey(
        Encuesta,
        on_delete=models.PROTECT,
        related_name='participaciones'
    )

    egresado = models.ForeignKey(
        'egresados.Egresado',
        on_delete=models.PROTECT,
        related_name='participaciones_encuestas'
    )

    fecha_inicio = models.DateTimeField(auto_now_add=True)

    fecha_finalizacion = models.DateTimeField(
        null=True,
        blank=True
    )

    class Meta:
        db_table = 'participaciones_encuesta'
        verbose_name = 'Participación en encuesta'
        verbose_name_plural = 'Participaciones en encuestas'
        ordering = ['-fecha_inicio']
        constraints = [
            models.UniqueConstraint(
                fields=['encuesta', 'egresado'],
                name='unique_participacion_encuesta_egresado'
            )
        ]

    def __str__(self):
        return f'{self.egresado} - {self.encuesta}'

class Pregunta(models.Model):

    class TipoPregunta(models.TextChoices):
        TEXTO = 'TEXTO', 'Respuesta abierta'
        OPCION_UNICA = 'OPCION_UNICA', 'Opción única'
        OPCION_MULTIPLE = 'OPCION_MULTIPLE', 'Opción múltiple'
        SI_NO = 'SI_NO', 'Sí / No'

    encuesta = models.ForeignKey(
        Encuesta,
        on_delete=models.CASCADE,
        related_name='preguntas'
    )

    enunciado = models.CharField(max_length=500)

    tipo = models.CharField(
        max_length=20,
        choices=TipoPregunta.choices
    )

    obligatoria = models.BooleanField(default=True)

    orden = models.PositiveSmallIntegerField(default=1)

    class Meta:
        db_table = 'preguntas_encuesta'
        verbose_name = 'Pregunta'
        verbose_name_plural = 'Preguntas'
        ordering = ['orden']

    def __str__(self):
        return self.enunciado

class OpcionPregunta(models.Model):

    pregunta = models.ForeignKey(
        Pregunta,
        on_delete=models.CASCADE,
        related_name='opciones'
    )

    texto = models.CharField(max_length=200)

    orden = models.PositiveSmallIntegerField(default=1)

    class Meta:
        db_table = 'opciones_pregunta'
        verbose_name = 'Opción de pregunta'
        verbose_name_plural = 'Opciones de preguntas'
        ordering = ['orden']

    def __str__(self):
        return self.texto

class Respuesta(models.Model):

    pregunta = models.ForeignKey(
        Pregunta,
        on_delete=models.CASCADE,
        related_name='respuestas'
    )

    participacion = models.ForeignKey(
        ParticipacionEncuesta,
        on_delete=models.CASCADE,
        related_name='respuestas',
        null=True,
        blank=True
    )


    respuesta = models.TextField()

    fecha_respuesta = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'respuestas_encuesta'
        verbose_name = 'Respuesta'
        verbose_name_plural = 'Respuestas'
        ordering = ['-fecha_respuesta']

    def __str__(self):
        if self.participacion:
            return f'{self.participacion.egresado} - {self.pregunta}'

        return f'Respuesta - {self.pregunta}'