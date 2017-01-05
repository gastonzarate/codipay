from django.shortcuts import render
from django.views.generic import TemplateView, FormView
from authemail import wrapper
from accounts.models import MyUser
from inicio.functions import variablesDashboard
from campania.models import Campania
from campania.forms import CampaniaForm
from django.core.urlresolvers import reverse


class CampaniaView(TemplateView):
    template_name = 'campania_home.html'

    def get_context_data(self, **kwargs):
        context = super(CampaniaView, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        context['campanias'] = Campania.objects.filter(user=user)

        return context

class DetalleCampaniaView(TemplateView):
    template_name = 'campania_detalle.html'
    id_campania = id

    def get_context_data(self, **kwargs):
        context = super(CampaniaView, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        context['campania'] = Campania.objects.filter(__id=self.id_campania)

        return context

class CrearCampaniaForm(FormView):
    template_name = 'campania_crear.html'
    form_class = CampaniaForm

    def get_context_data(self, **kwargs):
        context = super(CrearCampaniaForm, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        return context

    def form_valid(self, form):
        campania = form.save()

    def get_success_url(self):
        return reverse('campanias')