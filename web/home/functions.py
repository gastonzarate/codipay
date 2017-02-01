from django.core.mail import send_mail
from django.conf import settings


def send_email(email, asunto, mensaje):
    send_mail(subject=asunto,message="", from_email=settings.EMAIL_HOST_USER, recipient_list=[email] ,fail_silently=False,html_message=mensaje)

def variablesDashboard(context,perfil):
    context['nombre_completo'] = perfil.get_full_name()
    context['nombre'] = perfil.get_first_name()
    context['foto'] = perfil.photo_url()
    context['plan'] = perfil.get_name_plan()
    context['plan_inicia'] = (perfil.plan != None and perfil.plan.isInicia())
    return context

