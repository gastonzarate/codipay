from django.shortcuts import render
from django.shortcuts import render_to_response
from inicio.forms import FormularioContacto
from inicio.models import Cliente
from inicio.models import Pagina
from django.core.mail import send_mail
import random

# Create your views here.
def Inicio(request,codigo):
    codigo = int(codigo)

    if request.method=='POST':
        form = FormularioContacto(request.POST)
        if form.is_valid():
            nombre = form.clean_data['nombre']
            email = form.clean_data['email']
            #codigo = form.clean_data['codigo']

            cliente = Cliente.objects.filter(email=email)
            posicion = Cliente.objects.all().len()
            if cliente.len() == 1:
                cliente = cliente[0]
                if cliente.habilitado:
                    url = Pagina.url + "/cod/" + cliente.codigo
                    return render_to_response('agradecimiento.html',{'url':url,'posicion':posicion, 'referencia': cliente.cantidad_referencias})
                else:
                    emailVerificacion(cliente)
                    return render_to_response('verificacion.html',{'email':cliente.email})
            else:
                cliente = Cliente(nombre=nombre,email=email,codigo=hash(email),verificacion=hash(email+random.randrange(1000)))
                cliente.save()

                clienteReferencia = Cliente.objects.filter(codigo=codigo)
                if clienteReferencia.len() == 1:
                    clienteReferencia = clienteReferencia[0]
                    emailVerificacion(cliente, clienteReferencia.codigo)
                else:
                    emailVerificacion(cliente)
                return render_to_response('verificacion.html', {'email': cliente.email})

    else:
        form = FormularioContacto()
    return render_to_response('inicio.html',{'form':form})


def Agradecimiento(request,verificacion,codigoReferencia=-1):
    cliente = Cliente.objects.filter(verificacion=verificacion)[0]
    cliente.habilitado = True
    cliente.premium = True
    emailPremium(cliente)
    cliente.save()
    posicion = Cliente.objects.all().len()

    if codigoReferencia != -1:
        clienteReferencia = Cliente.objects.filter(codigo=codigoReferencia)[0]
        clienteReferencia.cantidad_referencias += 1
        if clienteReferencia.cantidad_referencias==3:
            clienteReferencia.premium = True
            emailPremium(clienteReferencia)
        clienteReferencia.save()
    return render_to_response('agradecimiento.html',{'url':Pagina.url + '/cod/' + cliente.codigo,'posicion':posicion,'referencias': cliente.cantidad_referencias})

def emailVerificacion(cliente, codigo = -1):
    redaccion_email = ""
    if codigo == -1:
        redaccion_email = " Algo"
    else:
        redaccion_email = "Otro algo"
    send_mail()

def emailPremium(cliente):
    redaccion_email = ""