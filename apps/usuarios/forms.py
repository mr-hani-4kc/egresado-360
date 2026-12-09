
from django import forms
from django.contrib.auth.models import User
from django.db import transaction

from apps.egresados.models import Egresado
from .models import PerfilUsuario


class UsuarioEgresadoForm(forms.ModelForm):

    egresado = forms.ModelChoiceField(
        queryset=Egresado.objects.all(),
        label='Egresado',
        empty_label='Selecciona un egresado',
        widget=forms.Select(attrs={
            'class': 'form-select'
        })
    )

    password = forms.CharField(
        label='Contraseña inicial',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control'
        })
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name']

        labels = {
            'username': 'Nombre de usuario',
            'email': 'Correo electrónico',
            'first_name': 'Nombres',
            'last_name': 'Apellidos',
        }

        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control'
            }),
            'first_name': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control'
            }),
        }

    def clean_egresado(self):
        egresado = self.cleaned_data['egresado']

        if PerfilUsuario.objects.filter(egresado=egresado).exists():
            raise forms.ValidationError(
                'Este egresado ya tiene una cuenta vinculada.'
            )

        return egresado

    @transaction.atomic
    def save(self, commit=True):
        usuario = super().save(commit=False)
        usuario.set_password(self.cleaned_data['password'])
        usuario.is_staff = False
        usuario.is_superuser = False

        if commit:
            usuario.save()
            PerfilUsuario.objects.create(
                usuario=usuario,
                egresado=self.cleaned_data['egresado']
            )

        return usuario



class UsuarioEditarForm(forms.ModelForm):

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'first_name',
            'last_name',
        ]

        labels = {
            'username': 'Nombre de usuario',
            'email': 'Correo electrónico',
            'first_name': 'Nombres',
            'last_name': 'Apellidos',
        }

        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control'
            }),
            'first_name': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control'
            }),
        }
