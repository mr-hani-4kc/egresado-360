
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from django.utils import timezone
from django.core.exceptions import ObjectDoesNotExist

from apps.encuestas.models import Encuesta, ParticipacionEncuesta
from apps.seguimiento.models import Seguimiento, ExperienciaLaboral
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.models import User
from .forms import UsuarioEgresadoForm, UsuarioEditarForm
from django.contrib import messages


@login_required
def redireccion_inicio(request):

    usuario = request.user

    # Administrador
    if usuario.is_superuser or usuario.is_staff:
        return redirect('reportes:inicio_reportes')

    # Egresado
    try:
        perfil = usuario.perfil

        if perfil.egresado:
            return redirect('usuarios:dashboard_egresado')

    except Exception:
        pass

    return redirect('cuentas:login')



@login_required
def dashboard_egresado(request):

    try:
        perfil = request.user.perfil
    except ObjectDoesNotExist:
        return redirect('cuentas:login')

    egresado = perfil.egresado

    if not egresado:
        return redirect('cuentas:login')

    hoy = timezone.localdate()

    # Encuestas disponibles
    encuestas_disponibles = Encuesta.objects.filter(
        activa=True,
        fecha_inicio__lte=hoy,
        fecha_fin__gte=hoy
    )

    # Encuestas completadas por el egresado
    encuestas_completadas = ParticipacionEncuesta.objects.filter(
        egresado=egresado,
        fecha_finalizacion__isnull=False,
        encuesta__in=encuestas_disponibles
    ).values_list('encuesta_id', flat=True)

    total_encuestas = encuestas_disponibles.count()

    total_completadas = len(set(encuestas_completadas))

    total_pendientes = total_encuestas - total_completadas

        # Experiencias laborales del egresado
    experiencias = ExperienciaLaboral.objects.filter(
        egresado=egresado
    ).select_related('empresa').order_by('-fecha_inicio')

    total_experiencias = experiencias.count()

    trabaja_actualmente = experiencias.filter(
        actualmente_trabaja=True
    ).exists()

    # Último seguimiento registrado
    ultimo_seguimiento = Seguimiento.objects.filter(
        egresado=egresado
    ).order_by('-fecha_contacto', '-id').first()

        # Datos académicos
    promocion = egresado.promocion
    programa = promocion.programa if promocion else None
    
    # Notificaciones del egresado
    from apps.notificaciones.models import Notificacion

    notificaciones = Notificacion.objects.filter(
        destinatario=request.user
    ).order_by('-fecha_creacion')[:5]

    total_notificaciones_pendientes = Notificacion.objects.filter(
        destinatario=request.user,
        leida=False
    ).count()


    context = {
        'egresado': egresado,
        'total_encuestas': total_encuestas,
        'total_completadas': total_completadas,
        'total_pendientes': total_pendientes,
        'experiencias': experiencias,
        'total_experiencias': total_experiencias,
        'trabaja_actualmente': trabaja_actualmente,
        'ultimo_seguimiento': ultimo_seguimiento,
        'promocion': promocion,
        'programa': programa,
        'notificaciones': notificaciones,
        'total_notificaciones_pendientes': total_notificaciones_pendientes,
    }

    return render(
        request,
        'usuarios/dashboard_egresado.html',
        context
    )


def es_administrador(user):
    return user.is_authenticated and (
        user.is_staff or user.is_superuser
    )


@login_required
@user_passes_test(es_administrador)
def listar_usuarios(request):

    usuarios = User.objects.filter(
        perfil__egresado__isnull=False
    ).select_related(
        'perfil',
        'perfil__egresado'
    ).order_by('username')

    return render(
        request,
        'usuarios/listar_usuarios.html',
        {'usuarios': usuarios}
    )


@login_required
@user_passes_test(es_administrador)
def crear_usuario(request):

    if request.method == 'POST':
        form = UsuarioEgresadoForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Cuenta de egresado creada correctamente.'
            )
            return redirect('usuarios:listar_usuarios')
    else:
        form = UsuarioEgresadoForm()

    return render(
        request,
        'usuarios/crear_usuario.html',
        {'form': form}
    )



@login_required
@user_passes_test(es_administrador)
def editar_usuario(request, pk):

    usuario = get_object_or_404(
        User,
        pk=pk,
        perfil__egresado__isnull=False
    )

    if request.method == 'POST':
        form = UsuarioEditarForm(
            request.POST,
            instance=usuario
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Usuario actualizado correctamente.'
            )

            return redirect('usuarios:listar_usuarios')

    else:
        form = UsuarioEditarForm(instance=usuario)

    return render(
        request,
        'usuarios/editar_usuario.html',
        {
            'form': form,
            'usuario': usuario
        }
    )
