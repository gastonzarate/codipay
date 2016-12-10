from django.shortcuts import render
from django.shortcuts import render_to_response
from inicio.forms import FormularioContacto
from inicio.models import Cliente,Pagina,Grupo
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

            cliente = Cliente.objects.filter(email=email)
            posicion = Cliente.objects.all().len()
            if cliente.len() == 1:
                cliente = cliente[0]
                if cliente.habilitado:
                    url = Pagina.url + "/cod/" + cliente.codigo
                    return render_to_response('agradecimiento.html',{'url':url,'posicion':posicion, 'referencia': cliente.grupo.cantidad_integrantes})
                else:
                    emailVerificacion(cliente)
                    return render_to_response('verificacion.html',{'email':cliente.email})
            else:
                cliente = Cliente(nombre=nombre,email=email,codigo=hash(email),verificacion=hash(email+random.randrange(1000)))

                clienteReferencia = Cliente.objects.filter(codigo=codigo)

                if clienteReferencia.len() == 1:
                    clienteReferencia = clienteReferencia[0]
                    cliente.grupo =  clienteReferencia.grupo

                    emailVerificacion(cliente, clienteReferencia.codigo)
                else:

                    grupo = Grupo(cantidad_integrantes=0)
                    grupo.save()

                    cliente.grupo = grupo
                    emailVerificacion(cliente)
                cliente.save()

                return render_to_response('verificacion.html', {'email': cliente.email})

    else:
        form = FormularioContacto()
    return render_to_response('inicio.html',{'form':form})


def Agradecimiento(request,verificacion):
    cliente = Cliente.objects.filter(verificacion=verificacion)[0]
    posicion = Cliente.objects.all().len()
    cliente.habilitado = True
    cliente.save()

    grupo = cliente.grupo
    grupo.cantidad_integrantes += 1
    grupo.save()

    if(grupo.cantidad_integrantes==3):
        clientes = Cliente.objects.filter(grupo=grupo)
        for c in clientes:
            if(c.habilitado):
                c.premium = True
                c.save()
                emailPremium(c)
                c.save()
    else:
        if (grupo.cantidad_integrantes>3):
            cliente.premium = True
            emailPremium(cliente)
            cliente.save()

    return render_to_response('agradecimiento.html',{'url':Pagina.url + '/cod/' + cliente.codigo,'posicion':posicion,'referencias': grupo.cantidad_integrantes})

def emailVerificacion(cliente, codigo = -1):
    redaccion_email = ""
    if codigo == -1:
        redaccion_email = " Algo"
    else:
        redaccion_email = "Otro algo"
    send_mail()

def emailPremium(cliente):
    redaccion_email = ""