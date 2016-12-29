from django.shortcuts import render
from django.template.loader import get_template
from django.template import Context
from inicio.forms import FormularioConsulta
from inicio.functions import enviarEmail
URL = "www.codilife.com"


def inicio(request):

    if request.method=='POST':
        form_con = FormularioConsulta(request.POST)
        if form_con.is_valid():
            pass

    else:
        form_con = FormularioConsulta()
        form = FormularioConsulta()
    return render(request,'inicio_index.html',{'form':form,'form_con':form_con})


 #  def emailVerificacion(cliente):
 #  mensaje=get_template("email_verificacion.html").render(Context({'nombre':cliente.nombre,'url':URL+"/agradecimiento/cod/"+str(cliente.verificacion)}))
 # enviarEmail(cliente,"Verificacion de Correo Codi",mensaje)

