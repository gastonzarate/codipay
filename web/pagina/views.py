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

