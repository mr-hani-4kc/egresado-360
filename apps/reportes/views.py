
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import Count

from apps.egresados.models import Egresado
from apps.seguimiento.models import Seguimiento, ExperienciaLaboral


@login_required
def inicio_reportes(request):

    total_egresados = Egresado.objects.count()

    total_trabajando = Egresado.objects.filter(
        experiencias_laborales__actualmente_trabaja=True
    ).distinct().count()

    total_seguimientos = Seguimiento.objects.count()

    total_experiencias = ExperienciaLaboral.objects.count()

    # Situación laboral según el último seguimiento de cada egresado
    situaciones = []

    categorias = Seguimiento.SituacionLaboral.choices

    for codigo, nombre in categorias:
        cantidad = 0

        egresados = Egresado.objects.filter(
            seguimientos__situacion_laboral=codigo
        ).distinct()

        for egresado in egresados:
            ultimo = egresado.seguimientos.order_by(
                '-fecha_contacto', '-id'
            ).first()

            if ultimo and ultimo.situacion_laboral == codigo:
                cantidad += 1

        situaciones.append({
            'nombre': nombre,
            'cantidad': cantidad,
        })

    context = {
        'total_egresados': total_egresados,
        'total_trabajando': total_trabajando,
        'total_seguimientos': total_seguimientos,
        'total_experiencias': total_experiencias,
        'situaciones': situaciones,
    }

    return render(request, 'reportes/inicio_reportes.html', context)
