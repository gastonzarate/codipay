from django.core.mail import send_mail
from django.conf import settings

def enviarEmail(cliente,asunto,mensaje):
    send_mail(subject=asunto,message="", from_email=settings.EMAIL_HOST_USER, recipient_list=[cliente.email] ,fail_silently=False,html_message=mensaje)

