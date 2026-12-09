
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError

from .models import Seguimiento, ExperienciaLaboral
from .forms import SeguimientoForm, ExperienciaLaboralForm




@login_required
def listar_seguimientos(request):
    seguimientos = Seguimiento.objects.select_related(
        'egresado',
        'empresa_registrada'
    ).all()

    return render(
        request,
        'seguimiento/listar_seguimientos.html',
        {'seguimientos': seguimientos}
    )


@login_required
def crear_seguimiento(request):
    if request.method == 'POST':
        form = SeguimientoForm(request.POST)

        if form.is_valid():
            seguimiento = form.save(commit=False)

            try:
                seguimiento.full_clean()
                seguimiento.save()
                return redirect('seguimiento:listar_seguimientos')
            except ValidationError as error:
                form.add_error(None, error)
    else:
        form = SeguimientoForm()

    return render(
        request,
        'seguimiento/crear_seguimiento.html',
        {'form': form}
    )




@login_required
def listar_experiencias(request):
    experiencias = ExperienciaLaboral.objects.select_related(
        'egresado',
        'empresa'
    ).all()

    return render(
        request,
        'seguimiento/listar_experiencias.html',
        {'experiencias': experiencias}
    )


@login_required
def crear_experiencia(request):
    if request.method == 'POST':
        form = ExperienciaLaboralForm(request.POST)

        if form.is_valid():
            experiencia = form.save(commit=False)

            try:
                experiencia.full_clean()
                experiencia.save()
                return redirect('seguimiento:listar_experiencias')
            except ValidationError as error:
                form.add_error(None, error)
    else:
        form = ExperienciaLaboralForm()

    return render(
        request,
        'seguimiento/crear_experiencia.html',
        {'form': form}
    )


@login_required
def ver_experiencia(request, pk):
    experiencia = get_object_or_404(
        ExperienciaLaboral.objects.select_related('egresado', 'empresa'),
        pk=pk
    )

    return render(
        request,
        'seguimiento/ver_experiencia.html',
        {'experiencia': experiencia}
    )


@login_required
def editar_experiencia(request, pk):
    experiencia = get_object_or_404(ExperienciaLaboral, pk=pk)

    if request.method == 'POST':
        form = ExperienciaLaboralForm(request.POST, instance=experiencia)

        if form.is_valid():
            experiencia = form.save(commit=False)

            try:
                experiencia.full_clean()
                experiencia.save()
                return redirect('seguimiento:listar_experiencias')
            except ValidationError as error:
                form.add_error(None, error)
    else:
        form = ExperienciaLaboralForm(instance=experiencia)

    return render(
        request,
        'seguimiento/crear_experiencia.html',
        {'form': form, 'editar': True}
    )


@login_required
def eliminar_experiencia(request, pk):
    experiencia = get_object_or_404(ExperienciaLaboral, pk=pk)

    if request.method == 'POST':
        experiencia.delete()
        return redirect('seguimiento:listar_experiencias')

    return render(
        request,
        'seguimiento/eliminar_experiencia.html',
        {'experiencia': experiencia}
    )
