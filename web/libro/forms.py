from django import forms


class FormularioEbook(forms.Form):
    email = forms.EmailField(widget=forms.TextInput(attrs={"type":"email","class":"campoform",
                                                           "placeholder":"E-mail","required":True}))
    nombre = forms.CharField(max_length=250,widget=forms.TextInput(attrs={'class':'campoform','placeholder':'Nombre',
                                                                          'required':True, 'type':'text'}))