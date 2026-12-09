
from django import forms
from .models import Seguimiento, ExperienciaLaboral


class SeguimientoForm(forms.ModelForm):

    class Meta:
        model = Seguimiento

        fields = [
            'egresado',
            'fecha_contacto',
            'estado_contacto',
            'medio_contacto',
            'situacion_laboral',
            'empresa',
            'actividad_independiente',
            'empresa_registrada',
            'cargo',
            'tipo_contrato',
            'remuneracion_mensual',
            'observaciones',
            'proxima_fecha',
        ]

        widgets = {
            'egresado': forms.Select(attrs={'class': 'form-select'}),
            'fecha_contacto': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'estado_contacto': forms.Select(attrs={'class': 'form-select'}),
            'medio_contacto': forms.Select(attrs={'class': 'form-select'}),
            'situacion_laboral': forms.Select(attrs={'class': 'form-select'}),
            'empresa': forms.TextInput(attrs={'class': 'form-control'}),
            'actividad_independiente': forms.TextInput(attrs={'class': 'form-control'}),
            'empresa_registrada': forms.Select(attrs={'class': 'form-select'}),
            'cargo': forms.TextInput(attrs={'class': 'form-control'}),
            'tipo_contrato': forms.Select(attrs={'class': 'form-select'}),
            'remuneracion_mensual': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01'
            }),
            'observaciones': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),
            'proxima_fecha': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }


class ExperienciaLaboralForm(forms.ModelForm):

    class Meta:
        model = ExperienciaLaboral

        fields = [
            'egresado',
            'empresa',
            'nombre_empresa',
            'cargo',
            'relacionado_carrera',
            'tipo_contrato',
            'fecha_inicio',
            'fecha_fin',
            'actualmente_trabaja',
        ]

        widgets = {
            'egresado': forms.Select(attrs={'class': 'form-select'}),
            'empresa': forms.Select(attrs={'class': 'form-select'}),
            'nombre_empresa': forms.TextInput(attrs={'class': 'form-control'}),
            'cargo': forms.TextInput(attrs={'class': 'form-control'}),
            'relacionado_carrera': forms.Select(
                choices=[
                    ('', 'Seleccione una opción'),
                    ('True', 'Sí'),
                    ('False', 'No'),
                ],
                attrs={'class': 'form-select'}
            ),
            'tipo_contrato': forms.Select(attrs={'class': 'form-select'}),
            'fecha_inicio': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'fecha_fin': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'actualmente_trabaja': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }
