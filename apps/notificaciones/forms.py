
from django import forms
from django.contrib.auth.models import User
from .models import Notificacion


class NotificacionForm(forms.ModelForm):

    destinatarios = forms.ModelMultipleChoiceField(
        queryset=User.objects.filter(
            perfil__egresado__isnull=False
        ).distinct(),
        label='Seleccionar egresados',
        required=False,
        widget=forms.SelectMultiple(attrs={
            'class': 'form-select',
            'size': 6
        })
    )

    enviar_a_todos = forms.BooleanField(
        required=False,
        label='Enviar a todos los egresados'
    )

    class Meta:
        model = Notificacion
        fields = ['titulo', 'mensaje', 'tipo']

        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Título de la notificación'
            }),
            'mensaje': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Escribe el mensaje...'
            }),
            'tipo': forms.Select(attrs={
                'class': 'form-select'
            }),
        }

        labels = {
            'titulo': 'Título',
            'mensaje': 'Mensaje',
            'tipo': 'Tipo de notificación',
        }

    def clean(self):
        cleaned_data = super().clean()
        destinatarios = cleaned_data.get('destinatarios')
        enviar_a_todos = cleaned_data.get('enviar_a_todos')

        if not enviar_a_todos and not destinatarios:
            raise forms.ValidationError(
                'Selecciona uno o varios egresados, o marca enviar a todos.'
            )

        return cleaned_data
