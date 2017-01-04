from django.shortcuts import render
from django.views.generic import TemplateView
from authemail import wrapper
from accounts.models import MyUser
from inicio.functions import variablesDashboard

# Create your views here.
class HomePagoView(TemplateView):
    template_name = 'pago_home.html'

    def get_context_data(self, **kwargs):
        context = super(HomePagoView, self).get_context_data(**kwargs)

        token = self.request.session['auth_token']

        account = wrapper.Authemail()
        response = account.users_me(token=token)

        #Obtengo el usuario
        user = MyUser.objects.get(email=response['email'])

        context = variablesDashboard(context,user)

        return context
