from django.conf import settings
from django.db import models


class Cultivo(models.Model):
    propietario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='cultivos',
    )
    nombre = models.CharField(max_length=100)
    especie = models.CharField(max_length=100, blank=True)
    notas = models.TextField(blank=True)
    fecha_siembra = models.DateField('fecha de siembra')

    class Meta:
        ordering = ['-fecha_siembra', '-pk']

    def __str__(self):
        return self.nombre
