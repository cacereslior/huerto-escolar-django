from django import forms

from .models import Cultivo


class CultivoForm(forms.ModelForm):
    class Meta:
        model = Cultivo
        fields = ['nombre', 'especie', 'fecha_siembra', 'notas']
        widgets = {
            'fecha_siembra': forms.DateInput(
                attrs={'type': 'date'}, format='%Y-%m-%d'
            ),
        }
