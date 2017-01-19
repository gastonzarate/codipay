from django.forms import ModelForm
from accounts.models import MyUser
from django import forms

class MyUserForm(ModelForm):
    class Meta:
        model = MyUser
        fields = ['first_name','last_name','company','photo']
        widgets = {
              'first_name': forms.TextInput(attrs={'placeholder':'Nombre', 'required': True,'class': 'form-control'}),
              'last_name': forms.TextInput(attrs={'placeholder': 'Apellido', 'required': True, 'class': 'form-control'}),
              'company': forms.TextInput(attrs={'placeholder': 'Compañia', 'required': True, 'class': 'form-control'}),
              'photo': forms.FileInput(attrs={'required': True, 'class': 'hide','name': 'file','accept': 'image/*','id':'inputImage'}),

            }
