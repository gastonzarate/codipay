from django.shortcuts import render
from django.template.context_processors import request
from django.views.generic import TemplateView, FormView, View
from authemail import wrapper
from accounts.models import MyUser
from home.functions import variablesDashboard
from landingpage.models import LandingPageBase, LandingPage
import os

# Create your views here.

def Editor(request):
    #Obtengo el landing page base
    id_plantilla = request.GET['id_plantilla']
    landing_base = LandingPageBase.objects.get(id=id_plantilla)

    #Obtengo el usuaruio
    token = request.session['auth_token']
    account = wrapper.Authemail()
    response = account.users_me(token=token)
    user = MyUser.objects.get(email=response['email'])

    #Crea la ruta de los landing del usuario si no esta creada
    nuevaruta = r'user/templates/'+user.email
    if not os.path.exists(nuevaruta): os.makedirs(nuevaruta)



        
    landing = LandingPage(nombre='LandingPage',landing_page_base=landing_base)



class Plantillas(TemplateView):
    template_name = 'pagina_plantillas.html'


    def get_context_data(self, **kwargs):
        context = super(Plantillas, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        context['landingspagebase'] = LandingPageBase.objects.all()

        return context

def VistaPrevia(request):
    id_plantilla = request.GET['id_plantilla']
    landing = LandingPageBase.objects.get(id=id_plantilla)
    return render(request=request,template_name="base/"+landing.nombre)


class CodigoQR(TemplateView):
    template_name = 'codeqr_codigo_qr.html'


    def get_context_data(self, **kwargs):
        context = super(CodigoQR, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        return context

class CodigoQRclientes(TemplateView):
    template_name = 'codeqr_commerce.html'


    def get_context_data(self, **kwargs):
        context = super(CodigoQRclientes, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        return context

