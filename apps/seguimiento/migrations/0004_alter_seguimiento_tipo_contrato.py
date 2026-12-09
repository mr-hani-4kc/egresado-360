
from django.db import migrations, models


def convertir_tipos_contrato(apps, schema_editor):
    Seguimiento = apps.get_model('seguimiento', 'Seguimiento')
    db_alias = schema_editor.connection.alias

    Seguimiento.objects.using(db_alias).filter(
        tipo_contrato='Contrato a plazo fijo'
    ).update(tipo_contrato='PLAZO_FIJO')


def revertir_tipos_contrato(apps, schema_editor):
    Seguimiento = apps.get_model('seguimiento', 'Seguimiento')
    db_alias = schema_editor.connection.alias

    Seguimiento.objects.using(db_alias).filter(
        tipo_contrato='PLAZO_FIJO'
    ).update(tipo_contrato='Contrato a plazo fijo')


class Migration(migrations.Migration):

    dependencies = [
        ('seguimiento', '0003_seguimiento_remuneracion_mensual_and_more'),
    ]

    operations = [
        migrations.RunPython(
            convertir_tipos_contrato,
            revertir_tipos_contrato
        ),
        migrations.AlterField(
            model_name='seguimiento',
            name='tipo_contrato',
            field=models.CharField(
                max_length=20,
                blank=True,
                choices=[
                    ('INDEFINIDO', 'Contrato indefinido'),
                    ('PLAZO_FIJO', 'Contrato a plazo fijo'),
                    ('SERVICIOS', 'Contrato por servicios'),
                    ('PRACTICAS', 'Convenio de prácticas'),
                    ('SIN_CONTRATO', 'Sin contrato'),
                    ('OTRO', 'Otro'),
                ],
            ),
        ),
    ]
