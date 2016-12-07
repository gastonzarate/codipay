from django.shortcuts import render
from django.shortcuts import render_to_response
from django.shortcuts import HttpResponse
from forms import FormularioContacto
from django.http import HttpResponseRedirect
from django.core.mail import send_mail

# Create your views here.
def Inicio(request):
    if request.method=='POST':
        form = FormularioContacto(request.POST)
        if form.is_valid():
            nombre = form.clean_data['nombre']
            email = form.clean_data['email']
            #codigo = form.clean_data['codigo']

            send_mail()

            return HttpResponseRedirect('/verificacion/')

    else:
        form = FormularioContacto()
        #form = FormularioContacto(initial={'codigo': codigo})
    return render_to_response('inicio.html',{'form':form})


def VerificarCorreo(request):
    return render_to_response('verificacioncorreo.html',{})

def Agradecimiento(request):
