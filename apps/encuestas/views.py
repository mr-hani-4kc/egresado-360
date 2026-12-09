from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ObjectDoesNotExist
from django.contrib import messages
from django.db import transaction, models
import json


from django.contrib.auth.decorators import user_passes_test
from django.forms import inlineformset_factory
from django.db.models import Count
from .models import Encuesta, ParticipacionEncuesta, Respuesta, Pregunta, OpcionPregunta
from .forms import PreguntaForm, EncuestaAdminForm, PreguntaAdminForm, OpcionPreguntaForm


@login_required
def listar_encuestas(request):

    hoy = timezone.localdate()

    encuestas = Encuesta.objects.filter(
        activa=True,
        fecha_inicio__lte=hoy,
        fecha_fin__gte=hoy
    ).order_by('-fecha_creacion')

    try:
        perfil = request.user.perfil
    except ObjectDoesNotExist:
        perfil = None

    encuestas_completadas = []

    if perfil and perfil.egresado:
        encuestas_completadas = list(
            ParticipacionEncuesta.objects.filter(
                egresado=perfil.egresado,
                fecha_finalizacion__isnull=False
            ).values_list('encuesta_id', flat=True)
        )

    return render(
        request,
        'encuestas/listar_encuestas.html',
        {
            'encuestas': encuestas,
            'encuestas_completadas': encuestas_completadas
        }
    )


@login_required
def responder_encuesta(request, encuesta_id):

    es_envio = request.method == 'POST'

    try:
        perfil = request.user.perfil
    except ObjectDoesNotExist:
        perfil = None

    if perfil is None or perfil.egresado is None:
        return render(
            request,
            'encuestas/sin_perfil.html'
        )

    egresado = perfil.egresado


    hoy = timezone.localdate()

    encuesta = get_object_or_404(
        Encuesta,
        id=encuesta_id,
        activa=True,
        fecha_inicio__lte=hoy,
        fecha_fin__gte=hoy
    )

    preguntas = encuesta.preguntas.all()
    
    participacion_existente = ParticipacionEncuesta.objects.filter(
        encuesta=encuesta,
        egresado=egresado,
        fecha_finalizacion__isnull=False
    ).exists()

    if participacion_existente:
        messages.warning(
            request,
            'Ya completaste esta encuesta. No puedes responderla nuevamente.'
        )
        return redirect('encuestas:listar_encuestas')

    formularios = [
        {
            'pregunta': pregunta,
            'formulario': PreguntaForm(
                request.POST if request.method == 'POST' else None,
                pregunta=pregunta,
                prefix=str(pregunta.id)
            )
        }
        for pregunta in preguntas
    ]

    if request.method == 'POST':

        formularios_validos = [
            item['formulario'].is_valid()
            for item in formularios
        ]

        if all(formularios_validos):

            with transaction.atomic():

                participacion, creada = ParticipacionEncuesta.objects.get_or_create(
                    encuesta=encuesta,
                    egresado=egresado
                )

                if participacion.fecha_finalizacion is not None:
                    messages.warning(
                        request,
                        'Ya completaste esta encuesta.'
                    )
                    return redirect('encuestas:listar_encuestas')

                # Eliminar respuestas anteriores si la participación
                # todavía no había sido finalizada.
                Respuesta.objects.filter(
                    participacion=participacion
                ).delete()

                for item in formularios:

                    pregunta = item['pregunta']
                    valor = item['formulario'].cleaned_data.get('respuesta')

                    if isinstance(valor, list):
                        valor = json.dumps(valor, ensure_ascii=False)

                    if valor is not None:
                        Respuesta.objects.create(
                            pregunta=pregunta,
                            participacion=participacion,
                            respuesta=str(valor)
                        )

                participacion.fecha_finalizacion = timezone.now()
                participacion.save(update_fields=['fecha_finalizacion'])

            messages.success(
                request,
                '¡Tus respuestas se guardaron correctamente!'
            )

            return redirect('encuestas:listar_encuestas')

    return render(
        request,
        'encuestas/responder_encuesta.html',
        {
            'encuesta': encuesta,
            'formularios': formularios
        }
    )


def es_administrador(user):
    return user.is_authenticated and user.is_staff


@login_required
@user_passes_test(es_administrador)
def administrar_encuestas(request):
    encuestas = Encuesta.objects.annotate(
        total_preguntas=Count('preguntas'),
        total_respuestas=Count(
            'participaciones',
            filter=models.Q(participaciones__fecha_finalizacion__isnull=False),
            distinct=True
        )
    ).order_by('-fecha_creacion')

    return render(
        request,
        'encuestas/admin/listar.html',
        {'encuestas': encuestas}
    )


@login_required
@user_passes_test(es_administrador)
def crear_encuesta(request):
    if request.method == 'POST':
        formulario = EncuestaAdminForm(request.POST)

        if formulario.is_valid():
            encuesta = formulario.save()
            messages.success(request, 'Encuesta creada correctamente.')
            return redirect('encuestas:gestionar_preguntas', encuesta_id=encuesta.id)
    else:
        formulario = EncuestaAdminForm()

    return render(request, 'encuestas/admin/formulario.html', {
        'formulario': formulario,
        'titulo': 'Crear encuesta'
    })


@login_required
@user_passes_test(es_administrador)
def editar_encuesta(request, encuesta_id):
    encuesta = get_object_or_404(Encuesta, id=encuesta_id)

    if request.method == 'POST':
        formulario = EncuestaAdminForm(request.POST, instance=encuesta)

        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Encuesta actualizada correctamente.')
            return redirect('encuestas:administrar_encuestas')
    else:
        formulario = EncuestaAdminForm(instance=encuesta)

    return render(request, 'encuestas/admin/formulario.html', {
        'formulario': formulario,
        'titulo': 'Editar encuesta'
    })


@login_required
@user_passes_test(es_administrador)
def gestionar_preguntas(request, encuesta_id):
    encuesta = get_object_or_404(Encuesta, id=encuesta_id)

    PreguntaFormSet = inlineformset_factory(
        Encuesta,
        Pregunta,
        form=PreguntaAdminForm,
        extra=1,
        can_delete=True
    )

    if request.method == 'POST':
        formset = PreguntaFormSet(request.POST, instance=encuesta)

        if formset.is_valid():
            preguntas = formset.save()
            messages.success(request, 'Preguntas guardadas correctamente.')
            return redirect('encuestas:administrar_encuestas')
    else:
        formset = PreguntaFormSet(instance=encuesta)

    return render(request, 'encuestas/admin/preguntas.html', {
        'encuesta': encuesta,
        'formset': formset
    })


@login_required
@user_passes_test(es_administrador)
def gestionar_opciones(request, pregunta_id):
    pregunta = get_object_or_404(
        Pregunta,
        id=pregunta_id
    )

    if pregunta.tipo not in [
        Pregunta.TipoPregunta.OPCION_UNICA,
        Pregunta.TipoPregunta.OPCION_MULTIPLE
    ]:
        messages.warning(
            request,
            'Esta pregunta no necesita opciones.'
        )
        return redirect(
            'encuestas:gestionar_preguntas',
            encuesta_id=pregunta.encuesta_id
        )

    OpcionFormSet = inlineformset_factory(
        Pregunta,
        OpcionPregunta,
        form=OpcionPreguntaForm,
        extra=1,
        can_delete=True
    )

    if request.method == 'POST':
        formset = OpcionFormSet(
            request.POST,
            instance=pregunta
        )

        if formset.is_valid():
            formset.save()
            messages.success(
                request,
                'Opciones guardadas correctamente.'
            )
            return redirect(
                'encuestas:gestionar_preguntas',
                encuesta_id=pregunta.encuesta_id
            )
    else:
        formset = OpcionFormSet(instance=pregunta)

    return render(
        request,
        'encuestas/admin/opciones.html',
        {
            'pregunta': pregunta,
            'formset': formset
        }
    )

@login_required
@user_passes_test(es_administrador)
def resultados_encuesta(request, encuesta_id):
    encuesta = get_object_or_404(Encuesta, id=encuesta_id)

    participaciones = ParticipacionEncuesta.objects.filter(
        encuesta=encuesta,
        fecha_finalizacion__isnull=False
    ).select_related(
        'egresado'
    ).order_by('-fecha_finalizacion')

    preguntas_resultados = []

    for pregunta in encuesta.preguntas.all():
        respuestas = Respuesta.objects.filter(
            pregunta=pregunta,
            participacion__encuesta=encuesta,
            participacion__fecha_finalizacion__isnull=False
        ).select_related(
            'participacion__egresado'
        ).order_by('participacion__egresado__apellidos')

        preguntas_resultados.append({
            'pregunta': pregunta,
            'respuestas': respuestas,
            'total_respuestas': respuestas.count()
        })

    return render(
        request,
        'encuestas/admin/resultados.html',
        {
            'encuesta': encuesta,
            'participaciones': participaciones,
            'total_participaciones': participaciones.count(),
            'preguntas_resultados': preguntas_resultados
        }
    )