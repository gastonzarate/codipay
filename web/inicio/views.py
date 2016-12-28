from django.shortcuts import render
from django.template.loader import get_template
from django.template import Context
from django.core.mail import send_mail
from django.conf import settings
from inicio.forms import FormularioConsulta

URL = "www.codilife.com"


def inicio(request):

    if request.method=='POST':
        form_con = FormularioConsulta(request.POST)
        if form_con.is_valid():
            send_mail("Consulta",form_con.cleaned_data['consulta'] + "// Email:" + form_con.cleaned_data['email'],
                      settings.EMAIL_HOST_USER,[settings.EMAIL_HOST_USER])
    else:
        form_con = FormularioConsulta()
        form = FormularioConsulta()
    return render(request,'inicio.html',{'form':form,'form_con':form_con})


def emailVerificacion(cliente):
    mensaje=get_template("email_verificacion.html").render(Context({'nombre':cliente.nombre,'url':URL+"/agradecimiento/cod/"+str(cliente.verificacion)}))
    enviarEmail(cliente,"Verificacion de Correo Codi",mensaje)

def emailPremium(cliente):
    mensaje = get_template("email_premium.html").render(Context({'nombre':cliente.nombre,'url':URL+"/cod/"+str(cliente.codigo)}))
    enviarEmail(cliente,"Felicitaciones ya podras accedear a nuestra Codi",mensaje)


def enviarEmail(cliente,asunto,mensaje):
    send_mail(subject=asunto,message="", from_email=settings.EMAIL_HOST_USER, recipient_list=[cliente.email] ,fail_silently=False,html_message=mensaje)

