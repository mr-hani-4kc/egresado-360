
from django import forms
from .models import Empresa


class EmpresaForm(forms.ModelForm):

    class Meta:
        model = Empresa
        fields = [
            'ruc',
            'razon_social',
            'sector_economico',
            'direccion',
            'estado',
        ]

        widgets = {
            'ruc': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese el RUC de 11 dígitos',
                'maxlength': '11',
            }),
            'razon_social': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese la razón social',
            }),
            'sector_economico': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej. Servicios, Comercio, Educación',
            }),
            'direccion': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese la dirección',
            }),
            'estado': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
            }),
        }
