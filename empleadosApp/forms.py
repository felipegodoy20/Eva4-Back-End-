from django import forms
from .models import Empleado


class EmpleadoForm(forms.ModelForm):
    nombre = forms.CharField(
        min_length=5,
        max_length=20,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
    )

    class Meta:
        model = Empleado
        fields = ['nombre', 'telefono', 'email']
        widgets = {
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }