
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.contrib import messages


from .models import Oportunidad
from .forms import OportunidadForm


def es_administrador(user):
    return user.is_staff or user.is_superuser


@login_required
def listar_oportunidades(request):
    hoy = timezone.localdate()

    oportunidades = Oportunidad.objects.filter(
        activa=True
    ).filter(
        Q(fecha_cierre__isnull=True) |
        Q(fecha_cierre__gte=hoy)
    ).order_by('-fecha_publicacion')

    return render(
        request,
        'oportunidades/listar_oportunidades.html',
        {'oportunidades': oportunidades}
    )


@login_required
@user_passes_test(es_administrador)
def crear_oportunidad(request):
    if request.method == 'POST':
        form = OportunidadForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Oportunidad registrada correctamente.')
            return redirect('oportunidades:listar')
    else:
        form = OportunidadForm()

    return render(
        request,
        'oportunidades/formulario_oportunidad.html',
        {'form': form}
    )



@login_required
@user_passes_test(es_administrador)
def editar_oportunidad(request, oportunidad_id):
    oportunidad = get_object_or_404(Oportunidad, id=oportunidad_id)

    if request.method == 'POST':
        form = OportunidadForm(request.POST, instance=oportunidad)

        if form.is_valid():
            form.save()
            messages.success(request, 'Oportunidad actualizada correctamente.')
            return redirect('oportunidades:listar')
    else:
        form = OportunidadForm(instance=oportunidad)

    return render(
        request,
        'oportunidades/formulario_oportunidad.html',
        {
            'form': form,
            'editar': True,
            'oportunidad': oportunidad
        }
    )
