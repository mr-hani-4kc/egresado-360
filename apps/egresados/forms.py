from django import forms
from .models import Egresado


class EgresadoForm(forms.ModelForm):

    class Meta:
        model = Egresado

        labels = {
            'codigo_institucional': 'Código institucional',
            'tipo_documento': 'Tipo de documento',
            'numero_documento': 'Número de documento',
            'nombres': 'Nombres',
            'apellidos': 'Apellidos',
            'sexo': 'Sexo',
            'fecha_nacimiento': 'Fecha de nacimiento',
            'correo_electronico': 'Correo electrónico',
            'telefono': 'Teléfono',
            'direccion': 'Dirección',
            'promocion': 'Programa y promoción',
            'fecha_egreso': 'Fecha de egreso',
            'activo': 'Egresado activo',
        }

        help_texts = {
            'codigo_institucional': 'Código asignado por el instituto (opcional).',
            'promocion': 'Selecciona la promoción a la que pertenece el egresado.',
        }

        fields = [
            'codigo_institucional',
            'tipo_documento',
            'numero_documento',
            'nombres',
            'apellidos',
            'sexo',
            'fecha_nacimiento',
            'correo_electronico',
            'telefono',
            'direccion',
            'promocion',
            'fecha_egreso',
            'activo',
        ]

        widgets = {
            'codigo_institucional': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese el código institucional'
            }),
            'tipo_documento': forms.Select(attrs={
                'class': 'form-select'
            }),
            'numero_documento': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese el número de documento'
            }),
            'nombres': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese los nombres'
            }),
            'apellidos': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese los apellidos'
            }),
            'sexo': forms.Select(attrs={
                'class': 'form-select'
            }),
            'fecha_nacimiento': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'correo_electronico': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'ejemplo@correo.com'
            }),
            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese el teléfono'
            }),
            'direccion': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese la dirección'
            }),
            'promocion': forms.Select(attrs={
                'class': 'form-select'
            }),
            'fecha_egreso': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'activo': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }
