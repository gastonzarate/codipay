from django.shortcuts import render
from django.views.generic import TemplateView
from authemail import wrapper
from accounts.models import MyUser
from home.functions import variablesDashboard

# Create your views here.

class HomePayView(TemplateView):
    template_name = 'pay_plans.html'

    def get_context_data(self, **kwargs):
        context = super(HomePayView, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])

        context = variablesDashboard(context,user)

        return context



class HomePayEndCreceView(TemplateView):
    template_name = 'pay_end_crece.html'

    def get_context_data(self, **kwargs):
        context = super(HomePayEndCreceView, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])

        context = variablesDashboard(context,user)

        return context



class HomePayEndEscalaView(TemplateView):
    template_name = 'pay_end_escala.html'

    def get_context_data(self, **kwargs):
        context = super(HomePayEndEscalaView, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])

        context = variablesDashboard(context,user)

        return context
