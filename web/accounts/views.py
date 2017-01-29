from __future__ import absolute_import

from django.core.urlresolvers import reverse
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.serializers import MyUserSerializer
from django.views.generic import FormView
from accounts.forms import MyUserForm
from home.functions import variablesDashboard


class MyUserMe(APIView):
    permission_classes = (IsAuthenticated,)
    serializer_class = MyUserSerializer

    def get(self, request, format=None):
        return Response(self.serializer_class(request.user).data)


class PerfilView(FormView):
    template_name = 'accounts_perfil.html'
    form_class = MyUserForm

    def get_context_data(self, **kwargs):
        context = super(PerfilView, self).get_context_data(**kwargs)
        perfil = self.request.user.get_profile()
        context = variablesDashboard(context, perfil)

        context['company'] = perfil.company
        return context

    def form_valid(self, form):
        token = self.request.session['auth_token']
        perfil = self.request.user.get_profile()
        user = self.request.user
        user.first_name = form.cleaned_data['first_name']
        user.last_name = form.cleaned_data['last_name']
        perfil.photo = form.cleaned_data['photo']
        perfil.company = form.cleaned_data['company']

        user.save()
        perfil.save()
        return super(PerfilView, self).form_valid(form)

    def get_success_url(self):
        return reverse('profile')

