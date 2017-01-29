from __future__ import absolute_import

from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render
from django.template import Context
from django.template.loader import get_template

from accounts.models import MyUser, CodeValidator, _generate_code
from django.core.urlresolvers import reverse
from django.http import HttpResponseRedirect
from django.views.generic import TemplateView
from django.views.generic.base import View
from django.views.generic.edit import FormView

from home.functions import send_email
from .forms import SignupForm, LoginForm


class SignupView(FormView):
    template_name = 'home_signup.html'
    form_class = SignupForm

    def form_valid(self, form):
        first_name = form.cleaned_data['first_name']
        last_name = form.cleaned_data['last_name']
        email = form.cleaned_data['email']
        password = form.cleaned_data['password']

        user = MyUser.objects.filter(email=email)
        code = 0
        if len(user)==0:
            user = MyUser.objects.create_user(email=email,password=password,last_name=last_name,first_name=first_name,username=email,
                                              verify_email= False)

        else:
            user=user[0]
            if user.verify_email:
                return HttpResponseRedirect(reverse('login_page'))
            else:
                code = CodeValidator.objects.filter(user=user)
                code.delete()

        code = CodeValidator(code=_generate_code(), user=user)
        code.save()

        url = 'http://www.codipay.co' + reverse('signup_verify') +'?code=' + str(code.code)
        mensaje = get_template("home_email_signup.html").render(
            Context({'name':user.get_first_name(),
                     'url': url}))
        asunto = "Hola " + user.get_first_name() + ". Por favor confirma tu correo electrónico."

        send_email(email=user.email, asunto=asunto, mensaje=mensaje)

        return super(SignupView, self).form_valid(form)

    def get_success_url(self):
        return reverse('signup_email_sent_page')

class SignupEmailSentView(TemplateView):
    template_name = 'home_signup_email_sent.html'

class SignupVerifyView(View):
    def get(self, request, format=None):
        code = request.GET.get('code', '')
        code = code[2:len(code)-1]
        code_validator = CodeValidator.objects.filter(code=code)

        # Handle other error responses from API
        if len(code_validator)!=1:
            return HttpResponseRedirect(reverse('signup_not_verified_page'))

        user = code_validator.first().user.activate_email()

        code = CodeValidator.objects.filter(user=user)
        code.delete()

        mensaje = get_template("home_email_welcome.html").render(
            Context({'name': user.get_first_name(),
                     'url_panel': 'http://www.codipay.co' + reverse('codeqr_commerce'),
                     'url_program': 'http://www.codipay.co' + reverse('codeqr_commerce_new'),
                     }))
        asunto = "Hola " + user.get_first_name() + ". Te damos la bienvenida a Codipay."

        send_email(email=user.email, asunto=asunto, mensaje=mensaje)

        return HttpResponseRedirect(reverse('signup_verified_page'))

class SignupVerifiedView(TemplateView):
    template_name = 'home_signup_verified.html'


class SignupNotVerifiedView(TemplateView):
    template_name = 'home_signup_not_verified.html'

class LoginView(FormView):
    template_name = 'home_login.html'
    form_class = LoginForm

    def get(self, request,**kwargs):

        user = request.user
        if user.is_authenticated():

            if user.plan == None or  user.plan.isInicia():
                return HttpResponseRedirect(reverse('codeqr_commerce'))
            else:
                return HttpResponseRedirect(reverse('codeqr_metrics'))

        return render(request,self.template_name,{'form':LoginForm()})

    def form_valid(self, form):
        email = form.cleaned_data['email']
        password = form.cleaned_data['password']

        user = authenticate(username=email, password=password)
        if user is not None and user.verify_email:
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
        return HttpResponseRedirect(reverse('inicio'))

class TermsAndConditionsView(TemplateView):
    template_name = 'home_terms_and_conditions.html'

class PrivatyPolicyView(TemplateView):
    template_name = 'home_privaty_policy.html'


        # mensaje = get_template("home_email_confirm_password.html").render(
        #     Context({'name': perfil.user.get_first_name(),
        #              'url': 'http://www.codipay.co' + reverse('signup_page')}))
        # asunto = "Confirmación Cambio de Contraseña"
        #
        # send_email(email=perfil.user.email, asunto=asunto, mensaje=mensaje)

