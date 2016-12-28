from django import forms


class FormularioConsulta(forms.Form):
    email = forms.EmailField(widget=forms.TextInput(attrs={"type":"email","class":"form-control campo-form-contacto ",
                                                           "placeholder":"E-mail de contacto","required":True}))
    consulta = forms.CharField(max_length=5000,min_length=5,widget=forms.TextInput(attrs={"class":"form-control campoconsulta "
                                                                                                   "campo-form-contacto", "placeholder":
                                                                                           "Ingrese su consulta", 'required':True}))
    nombre = forms.CharField(max_length=5000,widget=forms.TextInput(attrs={'class':'form-control','required':True, 'type':'text'}))
