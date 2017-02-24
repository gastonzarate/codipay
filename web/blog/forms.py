from django.forms import ModelForm
from django import forms
from blog.models import Suscripto


class SuscriptoForm(ModelForm):
    class Meta:
        model = Suscripto
        fields = ['email','name']
        widgets = {
            'email': forms.TextInput(attrs={'placeholder': 'Email', 'required': True,
                       'class': 'form-control', 'type': 'email'}),
            'name': forms.TextInput(
                attrs={'placeholder': 'Nombre', 'required': True, 'class': 'form-control'}),
        }
