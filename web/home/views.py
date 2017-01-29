from __future__ import absolute_import

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import render
from django.template import Context
from django.template.loader import get_template

from accounts.models import Perfil
from home.forms import FormularioConsulta
from django.core.urlresolvers import reverse
from django.http import HttpResponseRedirect
from django.views.generic import TemplateView
from django.views.generic.base import View
from django.views.generic.edit import FormView

from home.functions import send_email
from .forms import SignupForm, LoginForm, PasswordResetForm
from .forms import PasswordResetVerifiedForm, PasswordChangeForm


class SignupView(FormView):
    template_name = 'home_signup.html'
    form_class = SignupForm

    def form_valid(self, form):
        first_name = form.cleaned_data['first_name']
        last_name = form.cleaned_data['last_name']
        email = form.cleaned_data['email']
        password = form.cleaned_data['password']

        user = User.objects.create_user(email=email,password=password,last_name=last_name,first_name=first_name,username=email)
        user.save()

        perfil = Perfil(user=user,verified_email=False)
        perfil.set_code()
        perfil.save()

        mensaje = get_template("home_email_signup.html").render(
            Context({'name':perfil.user.get_first_name(),
                     'url': 'http://www.codipay.co' + reverse('signup_verify') +"?code="+perfil.code}))
        asunto = "Hola " + perfil.user.get_first_name() + ". Por favor confirma tu correo electrónico."

        send_email(email=perfil.user.email, asunto=asunto, mensaje=mensaje)

        return super(SignupView, self).form_valid(form)

    def get_success_url(self):
        return reverse('signup_email_sent_page')

class SignupEmailSentView(TemplateView):
    template_name = 'home_signup_email_sent.html'

class SignupVerifyView(View):
    def get(self, request, format=None):
        code = request.GET.get('code', '')

        perfil = Perfil.objects.filter(code=code)

        # Handle other error responses from API
        if len(perfil)!=1:
            return HttpResponseRedirect(reverse('signup_not_verified_page'))

        perfil = perfil[0]
        perfil.code= None
        perfil.verified_email=True
        perfil.save()

        mensaje = get_template("home_email_welcome.html").render(
            Context({'name': perfil.user.get_first_name(),
                     'url_panel': 'http://www.codipay.co' + reverse('codeqr_commerce'),
                     'url_program': 'http://www.codipay.co' + reverse('codeqr_commerce_new'),
                     }))
        asunto = "Hola " + perfil.user.get_first_name() + ". Te damos la bienvenida a Codipay."

        send_email(email=perfil.user.email, asunto=asunto, mensaje=mensaje)

        return HttpResponseRedirect(reverse('signup_verified_page'))

class SignupVerifiedView(TemplateView):
    template_name = 'home_signup_verified.html'


class SignupNotVerifiedView(TemplateView):
    template_name = 'home_signup_not_verified.html'

class LoginView(FormView):
    template_name = 'home_login.html'
    form_class = LoginForm

    def form_valid(self, form):
        email = form.cleaned_data['email']
        password = form.cleaned_data['password']

        user = authenticate(email=email, password=password)

        if user is not None:
            login(self.request, user)

        else:
        # Return an 'invalid login' error message.
            return self.form_invalid(form)

        return super(LoginView, self).form_valid(form)

    def get_success_url(self):
        return reverse('codeqr_commerce')


class LogoutView(View):
    def get(self, request):
        logout(request)
        return HttpResponseRedirect(reverse('home'))





        # mensaje = get_template("home_email_confirm_password.html").render(
        #     Context({'name': perfil.user.get_first_name(),
        #              'url': 'http://www.codipay.co' + reverse('signup_page')}))
        # asunto = "Confirmación Cambio de Contraseña"
        #
        # send_email(email=perfil.user.email, asunto=asunto, mensaje=mensaje)

