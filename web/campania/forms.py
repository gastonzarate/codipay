from campania.models import Campania
from django.forms import ModelForm
from django import forms

class CampaniaForm(ModelForm):
    class Meta:
        model = Campania
        fields = ['nombre','mensaje','redes_sociales','fecha_inicio','fecha_finalizacion','url_pagina_compartir','url_terminos_condiciones',
                  'url_politica_privacidad','url_aviso_legal','tipo_campania','archivo','archivo_url','max_ventas']
        widgets = {
             'nombre': forms.TextInput(attrs={'placeholder':'Ejemplo: Guia Gratuita: Como Vivir En Plenitud', 'required': True,
                                             'class': 'campo-texto'}),
             'mensaje': forms.Textarea(attrs={'placeholder':'La guia Gratuita del Escritor y Coach Andres Bossi, es un '
                                                                         'manual de vida que no te pudes permitir dejar de leer ¡Descarga la '
                                                                         'tuya gratis!', 'required': True, 'class':'campo-mensaje campo-texto'}),
             'redes_sociales': forms.SelectMultiple(attrs={'required': True}),
        #     'fecha_inicio': forms.DateInput(attr={}),
        #     'fecha_finalizacion': forms.DateInput(attr={}),
        #     'url_pagina_compartir': forms.URLInput(attr={}),
        #     'url_terminos_condiciones': forms.URLInput(attr={}),
        #     'url_politica_privacidad': forms.URLInput(attr={}),
        #     'url_aviso_legal': forms.URLInput(attr={}),
        #     'tipo_campania': forms.Select(attr={}),
        #     'archivo': forms.FileInput(attr={}),
        #     'archivo_url': forms.URLInput(attr={}),
        #     'max_ventas': forms.NumberInput(attrs={}),
        }




