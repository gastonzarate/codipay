from django import forms
from django.forms import ModelForm

from accounts.models import MyUser


class MyUserForm(ModelForm):
    class Meta:
        model = MyUser
        fields = ['first_name','last_name','company','photo','email']

        widgets = {
            'first_name' : forms.TextInput(attrs={'placeholder':'Nombre', 'required': True,'class': 'form-control'}),
            'last_name' : forms.TextInput(attrs={'placeholder': 'Apellido', 'required': True, 'class': 'form-control'}),
            'company' : forms.TextInput(attrs={'placeholder': 'Compañia', 'class': 'form-control'}),
            'email': forms.TextInput(attrs={'placeholder': 'Email', 'class': 'form-control', 'type':'email'}),

        }
