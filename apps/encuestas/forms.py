from django import forms

from .models import Pregunta, Encuesta,OpcionPregunta



class PreguntaForm(forms.Form):

    def __init__(self, *args, pregunta, **kwargs):
        super().__init__(*args, **kwargs)

        obligatorio = pregunta.obligatoria

        if pregunta.tipo == Pregunta.TipoPregunta.TEXTO:
            self.fields['respuesta'] = forms.CharField(
                required=obligatorio,
                widget=forms.Textarea(attrs={
                    'class': 'form-control',
                    'rows': 3,
                    'placeholder': 'Escribe tu respuesta...'
                })
            )

        elif pregunta.tipo == Pregunta.TipoPregunta.OPCION_UNICA:
            opciones = [
                (opcion.texto, opcion.texto)
                for opcion in pregunta.opciones.all()
            ]

            self.fields['respuesta'] = forms.ChoiceField(
                required=obligatorio,
                choices=opciones,
                widget=forms.RadioSelect
            )

        elif pregunta.tipo == Pregunta.TipoPregunta.OPCION_MULTIPLE:
            opciones = [
                (opcion.texto, opcion.texto)
                for opcion in pregunta.opciones.all()
            ]

            self.fields['respuesta'] = forms.MultipleChoiceField(
                required=obligatorio,
                choices=opciones,
                widget=forms.CheckboxSelectMultiple
            )

        elif pregunta.tipo == Pregunta.TipoPregunta.SI_NO:
            self.fields['respuesta'] = forms.ChoiceField(
                required=obligatorio,
                choices=[
                    ('Sí', 'Sí'),
                    ('No', 'No')
                ],
                widget=forms.RadioSelect
            )



class EncuestaAdminForm(forms.ModelForm):
    class Meta:
        model = Encuesta
        fields = [
            'titulo',
            'descripcion',
            'fecha_inicio',
            'fecha_fin',
            'activa'
        ]
        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese el título de la encuesta'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),
            'fecha_inicio': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'fecha_fin': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'activa': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }


class PreguntaAdminForm(forms.ModelForm):
    class Meta:
        model = Pregunta
        fields = ['enunciado', 'tipo', 'obligatoria', 'orden']
        widgets = {
            'enunciado': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Escriba la pregunta'
            }),
            'tipo': forms.Select(attrs={
                'class': 'form-select'
            }),
            'obligatoria': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
            'orden': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1
            }),
        }


class OpcionPreguntaForm(forms.ModelForm):
    class Meta:
        model = OpcionPregunta
        fields = ['texto', 'orden']
        widgets = {
            'texto': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Escriba una opción'
            }),
            'orden': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1
            }),
        }
