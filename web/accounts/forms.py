from django.contrib.auth.models import User
from django.forms import ModelForm
from django import forms

from accounts.models import Perfil


class MyUserForm(forms.Form):
    first_name= forms.TextInput(attrs={'placeholder':'Nombre', 'required': True,'class': 'form-control'}),
    last_name= forms.TextInput(attrs={'placeholder': 'Apellido', 'required': True, 'class': 'form-control'}),
    company= forms.TextInput(attrs={'placeholder': 'Compañia', 'required': True, 'class': 'form-control'}),
    photo= forms.FileInput(attrs={'required': True, 'class': 'hide','name': 'file','accept': 'image/*','id':'inputImage'}),

