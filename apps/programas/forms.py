
from django import forms
from .models import Programa, Promocion


class ProgramaForm(forms.ModelForm):
    class Meta:
        model = Programa
        fields = [
            'nombre',
            'descripcion',
            'estado',
        ]

        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del programa de estudios',
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Descripción del programa',
            }),
            'estado': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
            }),
        }


class PromocionForm(forms.ModelForm):
    class Meta:
        model = Promocion
        fields = [
            'programa',
            'anio_ingreso',
            'anio_egreso',
        ]

        widgets = {
            'programa': forms.Select(attrs={
                'class': 'form-select',
            }),
            'anio_ingreso': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Año de ingreso',
            }),
            'anio_egreso': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Año de egreso',
            }),
        }
