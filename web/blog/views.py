from django.core.urlresolvers import reverse
from django.http import Http404
from django.shortcuts import render

# Create your views here.
from django.views.generic import FormView
from django.views.generic import TemplateView

from accounts.models import _generate_code
from blog.emails import email_verify_suscriptor, email_welcome_blog
from blog.forms import SuscriptoForm
from blog.models import CodeValidatorBlog, Suscripto


class BlogView(TemplateView):
    template_name = 'blog.html'

class AboutView(TemplateView):
    template_name = 'blog_about.html'

def PostAtraerView(request):
    template_name = 'blog_post_atraer.html'
    suscripto = False
    if request.method == 'POST':
        form = SuscriptoForm(request.POST)

        if form.is_valid():
            suscriptor = form.save(commit=False)
            aux_subscriptor = Suscripto.objects.filter(email=suscriptor.email)
            if len(aux_subscriptor) == 0:
                suscriptor.save()
            else:
                suscriptor = aux_subscriptor[0]
                if suscriptor.confirmed and suscriptor.subscribe_email:
                    form.add_error("email", "El email ya se encuentra registrado")
                    return render(request,template_name,{'form':form,'exist': True})
                else:
                    suscriptor.subscribe_email = True
                    suscriptor.save()
                    code = CodeValidatorBlog.objects.filter(susciptor=suscriptor)
                    code.delete()

            code = CodeValidatorBlog(code=_generate_code(), susciptor=suscriptor)
            code.save()

            email_verify_suscriptor(code, suscriptor)
            suscripto = True
    else:
        form = SuscriptoForm()

    return render(request,template_name,{'form':form,'suscripto':suscripto})

def BlogUnsubscribe(request):
    cod = request.GET.get('cod','')
    subscriptors = Suscripto.objects.get(email=cod)
    subscriptors.subscribe_email = False
    subscriptors.save()
    return render(request, 'blog_unsubscribe.html', {'email': subscriptors.email})

def VerifyEmail(request):
    code = request.GET.get('code', '')
    code = code[2:len(code) - 1]
    code_validator = CodeValidatorBlog.objects.filter(code=code)

    # Handle other error responses from API
    if len(code_validator) != 1:
        return render(request,'blog_not_confirmed_email.html')

    suscriptor = code_validator.first().susciptor.activate_email()

    code = CodeValidatorBlog.objects.filter(susciptor=suscriptor)
    code.delete()

    email_welcome_blog(suscriptor)

    return render(request,'blog_confirmed_email.html')

