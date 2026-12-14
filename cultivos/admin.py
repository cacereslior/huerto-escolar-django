from django.contrib import admin

from .models import Cultivo


@admin.register(Cultivo)
class CultivoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'especie', 'fecha_siembra', 'propietario')
    list_filter = ('fecha_siembra',)
    search_fields = ('nombre', 'especie', 'propietario__username')
