from django.shortcuts import render
from django.views.generic import TemplateView, FormView, View
from authemail import wrapper
from accounts.models import MyUser
from inicio.functions import variablesDashboard
from campania.models import Campania
from campania.forms import CampaniaForm, FotoCampaniaForm
from django.core.urlresolvers import reverse
from django.utils.timezone import now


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

class DetalleCampaniaView(View):

    def get(self, request, format=None):
        id = request.GET.get('id', '')

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        request.session = variablesDashboard(request.session,user)

        request.session['campania'] = Campania.objects.filter(__id=self.id_campania)

        return render(request,'campania_detalle.html',request.context)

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
        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        # Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])

        campania = form.save(commit=False)

        campania.user = user
        campania.fecha_inicio = now()

        campania.save()

        self.request.session['id_campania'] = campania.id

        return super(CrearCampaniaForm, self).form_valid(form)

    def get_success_url(self):
        return reverse('campania_vista_previa')

class VistaPreviaCampania(FormView):
    template_name = 'campania_vista_previa.html'
    form_class = FotoCampaniaForm

    def get_context_data(self, **kwargs):
        context = super(VistaPreviaCampania, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        return context

    def form_valid(self, form):
        id_campania = self.request.session['id_campania']


        campania = Campania.objects.get(id=id_campania)

        campania.foto = form.cleaned_data['foto']
        campania.logo = form.cleaned_data['logo']

        campania.save()

        return super(FotoCampaniaForm, self).form_valid(form)

    def get_success_url(self):
        return reverse('campania_publica')


class PublicaCampania(TemplateView):
    template_name = 'campania_publica.html'


    def get_context_data(self, **kwargs):
        context = super(PublicaCampania, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)


        return context
