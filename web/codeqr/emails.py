from django.core.urlresolvers import reverse
from django.template import Context
from django.template.loader import get_template
from home.emails import send_email_hola, send_email_ramiro_villada


def email_premium(coupon,commerce):
    context = Context({'user_name':coupon.name, 'commerce_name': commerce.name_commerce, 'code': coupon.code.upper()})

    message_html = get_template("email/codeqr_code_premium.html").render(context)
    subject= "Hola " + coupon.name + ". Gracias por registrarte."
    message = get_template("email/codeqr_code_premium.txt").render(context)

    send_email_hola(email=coupon.email,subject=subject,message=message,message_html=message_html,from_email=commerce.name_commerce)

def email_free(coupon,commerce):
    context = Context({'user_name': coupon.name, 'commerce_name': commerce.name_commerce, 'code': coupon.code})

    message_html = get_template("email/codeqr_code_free.html").render(context)
    subject= "Hola " + coupon.name + ". Gracias por registrarte."
    message = get_template("email/codeqr_code_free.txt").render(context)

    send_email_hola(email=coupon.email,subject=subject,message=message,message_html=message_html)

def email_promotion_new(promotion):
    extension = '/codeqr/%i/%i/' % (promotion.commerce.id, promotion.id)
    context = Context({'name': promotion.commerce.user.get_first_name(), 'promotion_name': promotion.promotion,
             'url': 'http://www.codipay.co' + extension, 'url_promotion': 'http://www.codipay.co'+ reverse('codeqr_promotion')})

    message_html = get_template("email/codeqr_creation_program.html").render(context)
    message = get_template("email/codeqr_creation_program.txt").render(context)
    subject = "Felicidades " + promotion.commerce.user.get_first_name() + ". ¡Tu programa fue procesado con exito!."

    send_email_hola(email=promotion.commerce.user.email, subject=subject, message=message,message_html=message_html)

def email_promotion_cancel(promotion):
    context = Context({'name': promotion.commerce.user.get_first_name()})

    message_html = get_template("email/codeqr_promotion_cancel.html").render(context)
    message = get_template("email/codeqr_promotion_cancel.txt").render(context)
    subject = "Hola " + promotion.commerce.user.get_first_name() + ". Estás a punto de llevar tu negocio a otro nivel."

    send_email_ramiro_villada(email=promotion.commerce.user.email, subject=subject, message=message,message_html=message_html)

def email_promotion_cancel(promotion):
    context = Context({'name': promotion.commerce.user.get_first_name()})

    message_html = get_template("email/codeqr_promotion_cancel.html").render(context)
    message = get_template("email/codeqr_promotion_cancel.txt").render(context)
    subject = "Hola " + promotion.commerce.user.get_first_name() + ". Estás a punto de llevar tu negocio a otro nivel."

    send_email_ramiro_villada(email=promotion.commerce.user.email, subject=subject, message=message,message_html=message_html)
