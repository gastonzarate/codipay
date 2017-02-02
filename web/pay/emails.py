from django.core.urlresolvers import reverse
from django.template import Context
from django.template.loader import get_template

from home.emails import send_email_hola, send_email_samir_angulo


def email_suscription_premium(user):
    context = Context({'name': user.get_first_name(), 'url': 'http://www.codipay.co' + reverse('codeqr_promotion_new')})

    message_html = get_template("email/pay_premium.html").render(context)
    subject = "Hola " + user.get_first_name() + ". ¡Felicidades! Ahora tu cuenta es Premium."
    message = get_template("email/pay_premium.txt").render(context)

    send_email_hola(email=user.email, subject=subject, message=message,message_html=message_html)


def email_sucription_cancel(user):
    context = Context({'name': user.get_first_name()})

    message_html = get_template("email/pay_cancel.html").render(context)
    subject = "Hola " + user.get_first_name() + ". Estamos realmente tristes por tu partida ."
    message = get_template("email/pay_cancel.txt").render(context)

    send_email_samir_angulo(email=user.email, subject=subject, message=message,message_html=message_html)
