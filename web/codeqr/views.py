from django.core.urlresolvers import reverse
from django.views.generic import TemplateView, FormView

from authemail import wrapper
from codeqr.forms import *
from home.functions import variablesDashboard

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



class CodigoQRcrear(FormView):
    template_name = 'codeqr_crear.html'
    form_class = CodigoqrForm

    def get_context_data(self, **kwargs):
        context = super(CodigoQRcrear, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        # Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        # Coloco variables por defecto
        context = variablesDashboard(context, user)

        return context

    def form_valid(self, form):
        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        # Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])


        return super(CodigoQRcrear, self).form_valid(form)

    def get_success_url(self):
        return reverse('campania_vista_previa')

