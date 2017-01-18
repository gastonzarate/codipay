from campania.models import *
from django.forms import ModelForm
from django import forms
from pagina.models import Codigoqr

class CodigoqrForm(ModelForm):
    class Meta:
        model = Codigoqr
        fields = ['nombrenegocio','ciudad','descripcion']
        widgets = {
             'nombrenegocio': forms.TextInput(attrs={'placeholder':'Nike', 'required': True,
                                             'class': 'form-control'}),
             'ciudad': forms.TextInput(attrs={'placeholder':'New York', 'required': True, 'class':'form-control'}),
             'descripcion': forms.TextInput(attrs={'class':'form-control','placeholder':'Just do it', 'required': True}),
         }

