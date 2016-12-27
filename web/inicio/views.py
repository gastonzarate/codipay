from django.shortcuts import render
from django.template.loader import get_template
from django.template import Context
from inicio.forms import FormularioContacto,FormularioConsulta
from inicio.models import Cliente,Grupo
from django.core.mail import send_mail
import random
from django.conf import settings


URL = "www.codilife.com"

# Create your views here.
def Inicio(request,codigo=-1):
    codigo = int(codigo)

    if request.method=='POST':
        form = FormularioContacto(request.POST)
        if form.is_valid():
            nombre = form.cleaned_data['nombre']
            email = form.cleaned_data['email']

            cliente = Cliente.objects.filter(email=email)
            posicion = len(Cliente.objects.all())
            if len(cliente) == 1:
                cliente = cliente[0]
                if cliente.habilitado:
                    url = URL + "/cod/" + cliente.codigo
                    return render(request, 'agradecimiento.html', {'url':url, 'posicion':posicion, 'referencia': cliente.grupo.cantidad_integrantes})
                else:
                    emailVerificacion(cliente)
                    return render(request, 'verificar_correo.html', {'email':cliente.email})
            else:
                cliente = Cliente(nombre=nombre, email=email, codigo=hash(email), verificacion=hash(email+str(random.randrange(1000))))

                if(codigo !=-1):
                    clienteReferencia = Cliente.objects.filter(codigo=codigo)
                else:
                    clienteReferencia = []

                if len(clienteReferencia) == 1:
                    clienteReferencia = clienteReferencia[0]
                    cliente.grupo = clienteReferencia.grupo

                    emailVerificacion(cliente)
                else:

                    grupo = Grupo(cantidad_integrantes=0)
                    grupo.save()

                    cliente.grupo = grupo
                    emailVerificacion(cliente)
                cliente.save()

                return render(request,'verificar_correo.html',{'email': cliente.email})
        form_con = FormularioContacto(request.POST)
        if form_con.is_valid():
            send_mail("Consulta",form_con.cleaned_data['consulta'] + "// Email:" + form_con.cleaned_data['email'],
                      settings.EMAIL_HOST_USER,[settings.EMAIL_HOST_USER])
    else:
        form_con = FormularioConsulta()
        form = FormularioContacto()
    return render(request,'inicio.html',{'form':form,'form_con':form_con})


def Agradecimiento(request,verificacion):
    cliente = Cliente.objects.filter(verificacion=verificacion)[0]
    posicion = len(Cliente.objects.all())

    if cliente.habilitado==False:
        grupo = cliente.grupo
        grupo.cantidad_integrantes += 1
        grupo.save()

    cliente.habilitado = True
    cliente.save()

    if(grupo.cantidad_integrantes==3):
        clientes = Cliente.objects.filter(grupo=grupo)
        for c in clientes:
            if(c.habilitado):
                c.premium = True
                c.save()
                emailPremium(c)
    else:
        if (grupo.cantidad_integrantes>3):
            cliente.premium = True
            emailPremium(cliente)
            cliente.save()

    return render(request,'agradecimiento.html',{'url':URL + '/cod/' + str(cliente.codigo),'posicion':posicion,
                                                 'referencias': grupo.cantidad_integrantes})

def emailVerificacion(cliente):
    mensaje=get_template("email_verificacion.html").render(Context({'nombre':cliente.nombre,'url':URL+"/agradecimiento/cod/"+str(cliente.verificacion)}))
    enviarEmail(cliente,"Verificacion de Correo Codi",mensaje)

def emailPremium(cliente):
    mensaje = get_template("email_premium.html").render(Context({'nombre':cliente.nombre,'url':URL+"/cod/"+str(cliente.codigo)}))
    enviarEmail(cliente,"Felicitaciones ya podras accedear a nuestra Codi",mensaje)


def enviarEmail(cliente,asunto,mensaje):
    send_mail(subject=asunto,message="", from_email=settings.EMAIL_HOST_USER, recipient_list=[cliente.email] ,fail_silently=False,html_message=mensaje)

