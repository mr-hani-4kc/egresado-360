from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .models import Egresado
from .forms import EgresadoForm
from django.db.models import Q
from apps.programas.models import Programa
from django.core.paginator import Paginator

from django.http import HttpResponse
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter


@login_required
def listar_egresados(request):
    egresados = Egresado.objects.select_related(
        'promocion__programa'
    ).all()

    # Búsqueda por nombres, apellidos o documento
    busqueda = request.GET.get('buscar', '').strip()

    if busqueda:
        egresados = egresados.filter(
            Q(nombres__icontains=busqueda) |
            Q(apellidos__icontains=busqueda) |
            Q(numero_documento__icontains=busqueda) |
            Q(codigo_institucional__icontains=busqueda)
        )

    # Filtro por estado
    estado = request.GET.get('estado', '')

    if estado == 'activo':
        egresados = egresados.filter(activo=True)
    elif estado == 'inactivo':
        egresados = egresados.filter(activo=False)

    # Filtro por programa
    programa_id = request.GET.get('programa', '')

    if programa_id:
        egresados = egresados.filter(
            promocion__programa_id=programa_id
        )

    egresados = egresados.order_by('apellidos', 'nombres')

    # Paginación: 10 egresados por página
    paginador = Paginator(egresados, 10)
    numero_pagina = request.GET.get('page')
    pagina_actual = paginador.get_page(numero_pagina)

    return render(
        request,
        'egresados/listar_egresados.html',
        {
            'egresados': pagina_actual,
            'pagina_actual': pagina_actual,
            'total_egresados': Egresado.objects.count(),
            'egresados_activos': Egresado.objects.filter(activo=True).count(),
            'egresados_inactivos': Egresado.objects.filter(activo=False).count(),
            'programas': Programa.objects.filter(estado=True),
            'busqueda': busqueda,
            'estado_seleccionado': estado,
            'programa_seleccionado': programa_id,
        }
    )


@login_required
def crear_egresado(request):
    if request.method == 'POST':
        form = EgresadoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('egresados:listar')
    else:
        form = EgresadoForm()

    return render(
        request,
        'egresados/crear_egresado.html',
        {'form': form}
    )


@login_required
def editar_egresado(request, egresado_id):
    egresado = get_object_or_404(Egresado, id=egresado_id)

    if request.method == 'POST':
        form = EgresadoForm(request.POST, instance=egresado)

        if form.is_valid():
            form.save()
            return redirect('egresados:listar')
    else:
        form = EgresadoForm(instance=egresado)

    return render(
        request,
        'egresados/editar_egresado.html',
        {
            'form': form,
            'egresado': egresado,
        }
    )


@login_required
def detalle_egresado(request, egresado_id):
    egresado = get_object_or_404(
        Egresado.objects.select_related('promocion__programa'),
        id=egresado_id
    )

    return render(
        request,
        'egresados/detalle_egresado.html',
        {
            'egresado': egresado,
        }
    )



def generar_excel_egresados(egresados, nombre_archivo):
    libro = Workbook()
    hoja = libro.active
    hoja.title = 'Egresados'

    encabezados = [
        'Código institucional',
        'Tipo de documento',
        'Número de documento',
        'Nombres',
        'Apellidos',
        'Sexo',
        'Fecha de nacimiento',
        'Correo electrónico',
        'Teléfono',
        'Dirección',
        'Programa de estudios',
        'Promoción',
        'Fecha de egreso',
        'Estado'
    ]

    hoja.append(encabezados)

    # Estilo de encabezados
    for celda in hoja[1]:
        celda.font = Font(bold=True, color='FFFFFF')
        celda.fill = PatternFill(
            fill_type='solid',
            fgColor='102747'
        )
        celda.alignment = Alignment(horizontal='center')

    for egresado in egresados:
        promocion = egresado.promocion

        hoja.append([
            egresado.codigo_institucional or '',
            egresado.get_tipo_documento_display(),
            egresado.numero_documento,
            egresado.nombres,
            egresado.apellidos,
            egresado.get_sexo_display(),
            egresado.fecha_nacimiento,
            egresado.correo_electronico,
            egresado.telefono,
            egresado.direccion,
            promocion.programa.nombre if promocion else '',
            str(promocion) if promocion else '',
            egresado.fecha_egreso,
            'Activo' if egresado.activo else 'Inactivo'
        ])

    # Ajustar ancho de columnas
    for columna in hoja.columns:
        longitud = max(
            len(str(celda.value or '')) for celda in columna
        )
        hoja.column_dimensions[
            get_column_letter(columna[0].column)
        ].width = min(longitud + 3, 35)

    respuesta = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    respuesta['Content-Disposition'] = (
        f'attachment; filename="{nombre_archivo}.xlsx"'
    )

    libro.save(respuesta)
    return respuesta


@login_required
def exportar_todos_egresados(request):
    egresados = Egresado.objects.select_related(
        'promocion__programa'
    ).order_by('apellidos', 'nombres')

    return generar_excel_egresados(
        egresados,
        'todos_los_egresados'
    )


@login_required
def exportar_egresados_filtrados(request):
    egresados = Egresado.objects.select_related(
        'promocion__programa'
    ).all()

    busqueda = request.GET.get('buscar', '').strip()

    if busqueda:
        egresados = egresados.filter(
            Q(nombres__icontains=busqueda) |
            Q(apellidos__icontains=busqueda) |
            Q(numero_documento__icontains=busqueda) |
            Q(codigo_institucional__icontains=busqueda)
        )

    estado = request.GET.get('estado', '')

    if estado == 'activo':
        egresados = egresados.filter(activo=True)
    elif estado == 'inactivo':
        egresados = egresados.filter(activo=False)

    programa_id = request.GET.get('programa', '')

    if programa_id:
        egresados = egresados.filter(
            promocion__programa_id=programa_id
        )

    egresados = egresados.order_by('apellidos', 'nombres')

    return generar_excel_egresados(
        egresados,
        'egresados_filtrados'
    )
