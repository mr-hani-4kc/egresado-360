from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Empresa
from .forms import EmpresaForm
from apps.seguimiento.models import ExperienciaLaboral, Seguimiento
from django.http import HttpResponse
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment


@login_required
def listar_empresas(request):
    empresas = Empresa.objects.all().order_by('razon_social')

    total_empresas = empresas.count()
    empresas_activas = empresas.filter(estado=True).count()

    return render(
        request,
        'empresas/listar_empresas.html',
        {
            'empresas': empresas,
            'total_empresas': total_empresas,
            'empresas_activas': empresas_activas,
        }
    )


@login_required
def crear_empresa(request):
    if request.method == 'POST':
        form = EmpresaForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('empresas:listar')
    else:
        form = EmpresaForm()

    return render(
        request,
        'empresas/crear_empresa.html',
        {'form': form}
    )


@login_required
def editar_empresa(request, empresa_id):
    empresa = get_object_or_404(Empresa, id=empresa_id)

    if request.method == 'POST':
        form = EmpresaForm(request.POST, instance=empresa)

        if form.is_valid():
            form.save()
            return redirect('empresas:listar')
    else:
        form = EmpresaForm(instance=empresa)

    return render(
        request,
        'empresas/editar_empresa.html',
        {
            'form': form,
            'empresa': empresa,
        }
    )


@login_required
def detalle_empresa(request, empresa_id):
    empresa = get_object_or_404(Empresa, id=empresa_id)

    # Obtener experiencias laborales de esta empresa
    experiencias = ExperienciaLaboral.objects.filter(
        empresa=empresa
    ).select_related('egresado').order_by('-fecha_inicio')

    # Obtener seguimientos asociados a esta empresa
    seguimientos = Seguimiento.objects.filter(
        empresa_registrada=empresa
    ).select_related('egresado').order_by('-fecha_contacto')

    # Agrupar los registros por egresado para evitar duplicados
    vinculaciones = {}

    for experiencia in experiencias:
        egresado_id = experiencia.egresado_id

        if egresado_id not in vinculaciones:
            vinculaciones[egresado_id] = {
                'egresado': experiencia.egresado,
                'experiencia': experiencia,
                'seguimiento': None,
            }

    for seguimiento in seguimientos:
        egresado_id = seguimiento.egresado_id

        if egresado_id not in vinculaciones:
            vinculaciones[egresado_id] = {
                'egresado': seguimiento.egresado,
                'experiencia': None,
                'seguimiento': seguimiento,
            }
        else:
            vinculaciones[egresado_id]['seguimiento'] = seguimiento

    # Preparar la información para la plantilla
    egresados_vinculados = []

    for vinculacion in vinculaciones.values():
        experiencia = vinculacion['experiencia']
        seguimiento = vinculacion['seguimiento']

        if experiencia and experiencia.actualmente_trabaja:
            situacion = 'Actualmente trabaja'
        elif experiencia and experiencia.fecha_fin:
            situacion = 'Finalizó'
        elif seguimiento and seguimiento.situacion_laboral == 'EMPRESA':
            situacion = 'Trabaja en una empresa'
        else:
            situacion = 'Sin situación laboral confirmada'

        egresados_vinculados.append({
            'egresado': vinculacion['egresado'],
            'experiencia': experiencia,
            'seguimiento': seguimiento,
            'situacion': situacion,
        })

    return render(
        request,
        'empresas/detalle_empresa.html',
        {
            'empresa': empresa,
            'egresados': egresados_vinculados,
            'total_egresados': len(egresados_vinculados),
        }
    )


@login_required
def exportar_empresas_excel(request):
    empresas = Empresa.objects.all().order_by('razon_social')

    libro = Workbook()
    hoja = libro.active
    hoja.title = 'Empresas'

    # Encabezados
    encabezados = [
        'RUC',
        'Razón social',
        'Sector económico',
        'Dirección',
        'Estado',
        'Fecha de registro',
    ]

    hoja.append(encabezados)

    # Estilo de encabezados
    for celda in hoja[1]:
        celda.font = Font(bold=True, color='FFFFFF')
        celda.fill = PatternFill(
            start_color='173557',
            end_color='173557',
            fill_type='solid'
        )
        celda.alignment = Alignment(horizontal='center')

    # Datos de empresas
    for empresa in empresas:
        hoja.append([
            empresa.ruc,
            empresa.razon_social,
            empresa.sector_economico or 'No especificado',
            empresa.direccion or 'No registrada',
            'Activa' if empresa.estado else 'Inactiva',
            empresa.fecha_registro.strftime('%d/%m/%Y %H:%M')
                if empresa.fecha_registro else '',
        ])

    # Ajustar ancho de columnas
    anchos = [16, 35, 25, 35, 15, 23]

    for indice, ancho in enumerate(anchos, start=1):
        hoja.column_dimensions[
            hoja.cell(row=1, column=indice).column_letter
        ].width = ancho

    # Preparar descarga
    respuesta = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

    respuesta['Content-Disposition'] = (
        'attachment; filename="reporte_empresas.xlsx"'
    )

    libro.save(respuesta)

    return respuesta

