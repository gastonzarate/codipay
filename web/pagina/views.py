from django.views.generic import TemplateView, FormView, View
from authemail import wrapper
from accounts.models import MyUser
from inicio.functions import variablesDashboard

# Create your views here.

class Plantillas2(TemplateView):
    template_name = 'pagina_plantillas.html'


    def get_context_data(self, **kwargs):
        context = super(Plantillas2, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        return context

class Plantilla1(TemplateView):
    template_name = 'plantilla1.html'


    def get_context_data(self, **kwargs):
        context = super(Plantilla1, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        return context

class Plantilla2(TemplateView):
    template_name = 'plantilla2.html'


    def get_context_data(self, **kwargs):
        context = super(Plantilla2, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        return context

class Plantilla3(TemplateView):
    template_name = 'plantilla3.html'


    def get_context_data(self, **kwargs):
        context = super(Plantilla3, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        return context

class Plantilla4(TemplateView):
    template_name = 'plantilla4.html'


    def get_context_data(self, **kwargs):
        context = super(Plantilla4, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        return context

class Plantilla5(TemplateView):
    template_name = 'plantilla5.html'


    def get_context_data(self, **kwargs):
        context = super(Plantilla5, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        return context

class Plantilla6(TemplateView):
    template_name = 'plantilla6.html'


    def get_context_data(self, **kwargs):
        context = super(Plantilla6, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        return context

class Plantilla7(TemplateView):
    template_name = 'plantilla7.html'


    def get_context_data(self, **kwargs):
        context = super(Plantilla7, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        return context


class Plantilla8(TemplateView):
    template_name = 'plantilla8.html'


    def get_context_data(self, **kwargs):
        context = super(Plantilla8, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        return context


class Plantilla9(TemplateView):
    template_name = 'plantilla9.html'


    def get_context_data(self, **kwargs):
        context = super(Plantilla9, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        return context

class CodigoQR(TemplateView):
    template_name = 'codigo_qr.html'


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
    template_name = 'codigoqr_clientes.html'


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
