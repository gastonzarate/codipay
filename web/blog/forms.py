from django.forms import ModelForm
from django import forms
from blog.models import Suscripto


class SuscriptoForm(ModelForm):
    class Meta:
        model = Suscripto
        fields = ['email']
        widgets = {
            'email': forms.TextInput(attrs={'placeholder': 'Tu Email', 'required': True,
                       'class': 'form-control email', 'type': 'email', }),
        }
