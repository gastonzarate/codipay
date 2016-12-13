from django import forms

class FormularioContacto(forms.Form):
    nombre = forms.CharField(widget=forms.TextInput(attrs={"class":"form-control campo-form","placeholder":"Nombre","required":True}))
    email = forms.EmailField(widget=forms.TextInput(attrs={"class":"form-control campo-form","placeholder": "E-mail","required": True,
                                                           "type":"email"}))
