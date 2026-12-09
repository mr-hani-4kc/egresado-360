
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Notificacion
from django.contrib.auth.decorators import user_passes_test
from .forms import NotificacionForm


@login_required
def listar_notificaciones(request):
    notificaciones = Notificacion.objects.filter(
        destinatario=request.user
    )

    return render(
        request,
        'notificaciones/listar_notificaciones.html',
        {'notificaciones': notificaciones}
    )


@login_required
def marcar_leida(request, pk):
    notificacion = get_object_or_404(
        Notificacion,
        pk=pk,
        destinatario=request.user
    )

    if request.method == 'POST':
        notificacion.leida = True
        notificacion.save(update_fields=['leida'])
        messages.success(request, 'Notificación marcada como leída.')

    return redirect('notificaciones:listar_notificaciones')



def es_administrador(user):
    return user.is_authenticated and (
        user.is_staff or user.is_superuser
    )


@login_required
@user_passes_test(es_administrador)
def crear_notificacion(request):

    if request.method == 'POST':
        form = NotificacionForm(request.POST)

        if form.is_valid():
            if form.cleaned_data['enviar_a_todos']:
                destinatarios = form.fields[
                    'destinatarios'
                ].queryset
            else:
                destinatarios = form.cleaned_data['destinatarios']

            notificaciones = [
                Notificacion(
                    destinatario=usuario,
                    titulo=form.cleaned_data['titulo'],
                    mensaje=form.cleaned_data['mensaje'],
                    tipo=form.cleaned_data['tipo']
                )
                for usuario in destinatarios
            ]

            Notificacion.objects.bulk_create(notificaciones)

            messages.success(
                request,
                f'Notificación enviada correctamente a {len(notificaciones)} egresado(s).'
            )

            return redirect('notificaciones:listar_notificaciones')

    else:
        form = NotificacionForm()

    return render(
        request,
        'notificaciones/crear_notificacion.html',
        {'form': form}
    )
