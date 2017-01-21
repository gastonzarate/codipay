from django.core.mail import send_mail
from django.conf import settings
from accounts.models import MyUser
from authemail import wrapper


def send_email(email, asunto, mensaje):
    send_mail(subject=asunto,message="", from_email=settings.EMAIL_HOST_USER, recipient_list=[email] ,fail_silently=False,html_message=mensaje)

def variablesDashboard(context,user):
    context['nombre_completo'] = user.get_full_name()
    context['nombre'] = user.get_first_name()
    context['foto'] = user.photo_url()
    context['plan'] = user.get_name_plan()
    return context

def getUser(token):
    account = wrapper.Authemail()
    response = account.users_me(token=token)

    # Obtengo el usuario
    user = MyUser.objects.get(email=response['email'])
    return user

