from django import forms

class FormularioContacto(forms.Form):
    nombre = forms.CharField()
    email = forms.EmailField()
    #codigo = forms.IntegerField(widget=forms.HiddenInput(), required=False)