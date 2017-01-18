from django.shortcuts import render
from django.views.generic import TemplateView, FormView, View
from authemail import wrapper
from accounts.models import MyUser
from inicio.functions import variablesDashboard
from campania.models import Campania, EstadoCampania
from campania.forms import CampaniaForm, FotoCampaniaForm, BotonCampaniaForm
from django.core.urlresolvers import reverse
from django.utils.timezone import now


class CampaniaView(TemplateView):
    template_name = 'home_index.html'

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
        context = {}
        context = variablesDashboard(context,user)

        context['campania'] = Campania.objects.get(id=id)

        return render(request,'campania_detalle.html',context)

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

        #Creo la campania
        campania = form.save(commit=False)
        #Le agrego el usuario
        campania.user = user
        #Le agrego la fecha
        campania.fecha_inicio = now()

        campania.estado_campania = EstadoCampania.objects.get(nombre='Creada')

        #Guardo en la base de datos
        campania.save()

        #Le agrego las redes sociales
        campania.redes_sociales = form.cleaned_data['redes_sociales']
        # Guardo en la base de datos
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

        # Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        # Coloco variables por defecto

        context = variablesDashboard(context,user)

        return context

    def form_valid(self, form):
        id_campania = self.request.session['id_campania']

        campania = Campania.objects.get(id=id_campania)

        campania.fondo = form.cleaned_data['fondo']
        campania.logo = form.cleaned_data['logo']

        campania.save()

        return super(VistaPreviaCampania, self).form_valid(form)

    def get_success_url(self):
        return reverse('campania_publica')


class EstadisticasCampaniaView(View):

    def get(self, request, format=None):
        id = request.GET.get('id', '')

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = {}
        context = variablesDashboard(context,user)

        context['campania'] = Campania.objects.get(id=id)

        return render(request,'campania_estadistica.html',context)



class PublicaCampania(TemplateView):
    template_name = 'campania_publica.html'


    def get_context_data(self, **kwargs):
        context = super(PublicaCampania, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']
        id = self.request.session['id_campania']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        context['campania'] = Campania.objects.get(id=id)

        return context


class LandingsCampaniaView(TemplateView):
    template_name = 'campania_landings.html'

    def get_context_data(self, **kwargs):
        context = super(LandingsCampaniaView, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)


        #context['landing'] = Campania.objects.get(id=id)

        return context

class PopupCampaniaView(TemplateView):
    template_name = 'campania_vp_popup.html'

    def get_context_data(self, **kwargs):
        context = super(PopupCampaniaView, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        context = variablesDashboard(context,user)

        #context['landing'] = Campania.objects.get(id=id)

        return context


class CampaniaPersonalizarBoton(FormView):
    template_name = 'campania_personalizar.html'
    form_class = BotonCampaniaForm


    def get_context_data(self, **kwargs):
        context = super(CampaniaPersonalizarBoton, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])
        #Coloco variables por defecto
        context = variablesDashboard(context,user)

        context = variablesDashboard(context,user)

        #context['landing'] = Campania.objects.get(id=id)

        return context

    def form_valid(self, form):

        id_campania = self.request.session['id_campania']

        campania = Campania.objects.get(id=id_campania)

        # Creo el boton

        btn = form.save()
        campania.boton = btn
        # Guardo en la base de datos
        campania.save()

        return super(CampaniaPersonalizarBoton, self).form_valid(form)

    def get_success_url(self):
        return reverse('campania_publica')
