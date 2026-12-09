
from django import forms
from .models import Oportunidad


class OportunidadForm(forms.ModelForm):

    class Meta:
        model = Oportunidad
        fields = [
            'titulo',
            'tipo',
            'descripcion',
            'entidad',
            'requisitos',
            'modalidad',
            'ubicacion',
            'fecha_publicacion',
            'fecha_cierre',
            'enlace_postulacion',
            'contacto',
            'activa',
        ]

        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Título de la oportunidad'
            }),
            'tipo': forms.Select(attrs={
                'class': 'form-select'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4
            }),
            'entidad': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'requisitos': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),
            'modalidad': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'ubicacion': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'fecha_publicacion': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'fecha_cierre': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'enlace_postulacion': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://...'
            }),
            'contacto': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'activa': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }
