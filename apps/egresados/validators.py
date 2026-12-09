
import re
from django.core.exceptions import ValidationError


def validar_documento(tipo, numero):
    numero = numero.strip().upper()

    if tipo == 'DNI':
        if not re.fullmatch(r'\d{8}', numero):
            raise ValidationError(
                'El DNI debe contener exactamente 8 dígitos.'
            )

    elif tipo == 'CE':
        if not re.fullmatch(r'[A-Z0-9]{9,12}', numero):
            raise ValidationError(
                'El Carné de Extranjería debe contener entre 9 y 12 caracteres alfanuméricos.'
            )

    elif tipo == 'PASAPORTE':
        if not re.fullmatch(r'[A-Z0-9]{6,12}', numero):
            raise ValidationError(
                'El pasaporte debe contener entre 6 y 12 caracteres alfanuméricos.'
            )
