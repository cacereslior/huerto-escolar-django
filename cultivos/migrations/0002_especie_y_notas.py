from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('cultivos', '0001_initial')]

    operations = [
        migrations.RenameField(
            model_name='cultivo', old_name='descripcion', new_name='notas',
        ),
        migrations.AlterField(
            model_name='cultivo', name='notas', field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name='cultivo', name='especie',
            field=models.CharField(blank=True, max_length=100),
        ),
    ]
