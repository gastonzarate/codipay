from __future__ import absolute_import

from django.core.urlresolvers import reverse

from accounts.serializers import MyUserSerializer
from django.views.generic import FormView
from accounts.forms import MyUserForm
from home.functions import variablesDashboard



class PerfilView(FormView):
    template_name = 'accounts_perfil.html'
    form_class = MyUserForm

    def get_context_data(self, **kwargs):
        context = super(PerfilView, self).get_context_data(**kwargs)
        user = self.request.user
        context = variablesDashboard(context, user)

        context['form'] = MyUserForm(instance=user)
        return context

    def form_valid(self, form):
        user = self.request.user
        user.first_name = form.cleaned_data['first_name']
        user.last_name = form.cleaned_data['last_name']
        user.company = form.cleaned_data['company']
        if self.request.POST.get('change_photo', '') != user.photo_url():
            user.photo = form.cleaned_data['photo']

        user.save()
        return super(PerfilView, self).form_valid(form)

    def get_success_url(self):
        return reverse('profile')

