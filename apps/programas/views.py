
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Programa, Promocion
from .forms import ProgramaForm, PromocionForm


@login_required
def listar_programas(request):
    programas = Programa.objects.prefetch_related('promociones').all()

    return render(request, 'programas/listar_programas.html', {
        'programas': programas,
    })


@login_required
def crear_programa(request):
    if request.method == 'POST':
        form = ProgramaForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('programas:listar_programas')
    else:
        form = ProgramaForm()

    return render(request, 'programas/crear_programa.html', {
        'form': form,
    })


@login_required
def editar_programa(request, pk):
    programa = get_object_or_404(Programa, pk=pk)

    if request.method == 'POST':
        form = ProgramaForm(request.POST, instance=programa)

        if form.is_valid():
            form.save()
            return redirect('programas:listar_programas')
    else:
        form = ProgramaForm(instance=programa)

    return render(request, 'programas/editar_programa.html', {
        'form': form,
        'programa': programa,
    })


@login_required
def crear_promocion(request):
    if request.method == 'POST':
        form = PromocionForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('programas:listar_programas')
    else:
        form = PromocionForm()

    return render(request, 'programas/crear_promocion.html', {
        'form': form,
    })


@login_required
def editar_promocion(request, pk):
    promocion = get_object_or_404(Promocion, pk=pk)

    if request.method == 'POST':
        form = PromocionForm(request.POST, instance=promocion)

        if form.is_valid():
            form.save()
            return redirect('programas:listar_programas')
    else:
        form = PromocionForm(instance=promocion)

    return render(request, 'programas/editar_promocion.html', {
        'form': form,
        'promocion': promocion,
    })
