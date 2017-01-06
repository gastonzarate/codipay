from campania.models import Campania
from django.forms import ModelForm
from django import forms

class CampaniaForm(ModelForm):
    class Meta:
        model = Campania
        fields = ['nombre','mensaje','redes_sociales','fecha_finalizacion','url_pagina_compartir','url_terminos_condiciones',
                  'url_politica_privacidad','url_aviso_legal','tipo_campania','archivo','archivo_url','max_ventas']
        widgets = {
             'nombre': forms.TextInput(attrs={'placeholder':'Ejemplo: Guia Gratuita: Como Vivir En Plenitud', 'required': True,
                                             'class': 'campo-texto'}),
             'mensaje': forms.Textarea(attrs={'placeholder':'La guia Gratuita del Escritor y Coach Andres Bossi, es un '
                                                                         'manual de vida que no te pudes permitir dejar de leer ¡Descarga la '
                                                                         'tuya gratis!', 'required': True, 'class':'campo-mensaje campo-texto'}),
             'redes_sociales': forms.CheckboxSelectMultiple(attrs={}),
             'fecha_finalizacion': forms.DateInput(attrs={'class':'campo-texto','type':'date'}),
             'url_pagina_compartir': forms.URLInput(attrs={'required':True, 'placeholder':'Ejemplo: http://www.guiagratuita.com',
                                                           'type':'url','class':'campo-texto'}),
             'url_terminos_condiciones': forms.URLInput(attrs={'class':'campo-texto',
                                                               'placeholder':'Ejemplo: http://www.guiagratuita.com/terminos_condiciones'}),
             'url_politica_privacidad': forms.URLInput(attrs={'class':'campo-texto',
                                                              'placeholder':'Ejemplo: http://www.guiagratuita.com/privacidad'}),
             'url_aviso_legal': forms.URLInput(attrs={'class':'campo-texto',
                                                      'placeholder':'Ejemplo: http://www.guiagratuita.com/legal'}),
             'tipo_campania': forms.Select(attrs={'required':True}),
             'archivo': forms.FileInput(attrs={'class':'archivo'}),
             'archivo_url': forms.URLInput(attrs={'type':'url','class':'archivo',
                                                  'placeholder':'http://www.guiagratuita.com/vivirenplenitud_PDF',
                                                    'class':'campo-texto'
                                                  }),
             'max_ventas': forms.NumberInput(attrs={'class':'campo-texto','placeholder':'Ejemplo:5000'}),
        }

class FotoCampaniaForm(ModelForm):
    class Meta:
        model = Campania
        fields = ['fondo','logo']
        widgets = {
            'fondo': forms.FileInput(attrs={'required':True}),
            'logo': forms.FileInput(attrs={'required': True}),
        }



