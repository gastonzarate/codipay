from django.core.urlresolvers import reverse
from django.template.loader import get_template
from django.core.mail import send_mail
from django.conf import settings


def email_notify_change_password(user):
    context = {'name': user.get_first_name(),
                 'url': 'https://www.codipay.co' + reverse('signup_page')}
    mensaje = get_template("email/home_confirm_password.html").render(context)
    asunto = "Confirmación Cambio de Contraseña"

    send_email(email=user.email, asunto=asunto, mensaje=mensaje)


def email_verify_password(code,user):
    url = 'http://www.codipay.co' + reverse('signup_verify') + '?code=' + str(code.code)
    context = {'name': user.get_first_name(),'url': url}

    message_html = get_template("email/home_signup.html").render(context)
    subject = "Hola " + user.get_first_name() + ". Por favor confirma tu correo electrónico."
    message = get_template("email/home_signup.txt").render(context)

    send_email_hola(email=user.email, subject=subject,message=message, message_html=message_html)


def email_welcome(user):
    context = {'name': user.get_first_name(),'url_panel': 'http://www.codipay.co' + reverse('codeqr_commerce'),
                'url_program': 'http://www.codipay.co' + reverse('codeqr_commerce_new')}

    message_html = get_template("email/home_welcome.html").render(context)
    subject = "Hola " + user.get_first_name() + ". Te damos la bienvenida a Codipay."
    message = get_template("email/home_welcome.txt").render(context)

    send_email_hola(email=user.email, subject=subject,message=message, message_html=message_html)

def email_contact_technical(contact):
    context = {'contact': contact}

    message_html = ""
    subject = "Soporte Tecnico"
    message = get_template("email/home_contact.txt").render(context)

    send_email_soporte(email=settings.EMAIL_HOST_USER_SOPORTE, subject=subject, message=message, message_html=message_html)

def email_contact_commercial(contact):
    context = {'contact': contact}

    message_html = ""
    subject = "Soporte Comercial"
    message = get_template("email/home_contact.txt").render(context)

    send_email_felicidad(email=settings.EMAIL_HOST_USER_FELICIDAD, subject=subject, message=message, message_html=message_html)


def send_email_hola(email, subject,message, message_html,from_email="Codipay",user=None):
    send_email(email,subject,message,message_html,from_email,settings.EMAIL_HOST_USER,settings.EMAIL_HOST_PASSWORD)


def send_email_samir_angulo(email, subject,message, message_html,from_email="Samir de Codipay",user=None):
    send_email(email,subject,message,message_html,from_email,settings.EMAIL_HOST_USER_SAMIR_ANGULO ,settings.EMAIL_HOST_PASSWORD_SAMIR_ANGULO)


def send_email_ramiro_villada(email, subject,message, message_html,from_email="Ramiro de Codipay",user=None):
    send_email(email,subject,message,message_html,from_email,settings.EMAIL_HOST_USER_RAMIRO_VILLADA ,settings.EMAIL_HOST_PASSWORD_RAMIRO_VILLADA)


def send_email_javier_vidal(email, subject,message, message_html,from_email="Javier de Codipay",user=None):
    send_email(email,subject,message,message_html,from_email,settings.EMAIL_HOST_USER_JAVIER_VIDAL,settings.EMAIL_HOST_PASSWORD_JAVIER_VIDAL)


def send_email_gaston_zarate(email, subject,message, message_html,from_email="Gaston de Codipay",user=None):
    send_email(email,subject,message,message_html,from_email,settings.EMAIL_HOST_USER_GASTON_ZARATE,settings.EMAIL_HOST_PASSWORD_GASTON_ZARATE)


def send_email_soporte(email, subject,message, message_html,user=None):
    send_email(email,subject,message,message_html,"Javier Vidal",settings.EMAIL_HOST_USER_SOPORTE,settings.EMAIL_HOST_PASSWORD_SOPORTE)


def send_email_finanzas(email, subject,message, message_html,user=None):
    send_email(email,subject,message,message_html,"Samir Angulo",settings.EMAIL_HOST_USER_FINANZAS ,settings.EMAIL_HOST_PASSWORD_FINANZAS)


def send_email_felicidad(email, subject,message, message_html,user=None):
    send_email(email,subject,message,message_html,"Ramiro Villada",settings.EMAIL_HOST_USER_FELICIDAD,settings.EMAIL_HOST_PASSWORD_FELICIDAD)


def send_email(email,subject,message,message_html,from_email,auth_user,auth_password,user=None):
    if user == None or (user != None and user.subscribe_email):
        if settings.PRODUCTION:
            send_mail(subject=subject,message=message, from_email=auth_user,auth_user=auth_user,auth_password=auth_password,
                      recipient_list=[email] ,fail_silently=True,html_message=message_html)
        else:
            send_mail(subject=subject, message=message, from_email=auth_user, auth_user=settings.EMAIL_HOST_USER_DEBUG,
                      auth_password=settings.EMAIL_HOST_PASSWORD_DEBUG,
                      recipient_list=[email], fail_silently=False, html_message=message_html)
