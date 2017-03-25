from django.contrib.sites.models import Site
from django.core.urlresolvers import reverse
from django.template.loader import get_template
from home.emails import send_email_hola

def email_confirm_email(coupon,commerce,code):
    url = Site.objects.get_current().domain + reverse('share_client_verify_email') + '?code=' + str(code.code)

    context = {'name':coupon.client_promotion.name, 'commerce_name': commerce.name_commerce, 'url':url,'cod':coupon.client_promotion.email}

    message_html = get_template("email/codeqr_confirm_email.html").render(context)
    subject= "Hola " + coupon.client_promotion.name + ". Por favor verifica tu correo."
    message = get_template("email/codeqr_confirm_email.txt").render(context)

    send_email_hola(email=coupon.client_promotion.email,subject=subject,message=message,message_html=message_html,from_email=commerce.name_commerce)

def email_premium(coupon,commerce):
    context = {'user_name':coupon.client_promotion.name, 'commerce_name': commerce.name_commerce, 'promotion':coupon.promotion, 'code': coupon.client_promotion.code.upper(),
               'cod': coupon.client_promotion.email}

    message_html = get_template("email/codeqr_code_premium.html").render(context)
    subject= "Hola " + coupon.client_promotion.name + ". Gracias por registrarte."
    message = get_template("email/codeqr_code_premium.txt").render(context)

    send_email_hola(email=coupon.client_promotion.email,subject=subject,message=message,message_html=message_html,from_email=commerce.name_commerce)

def email_free(coupon,commerce):
    context = {'user_name': coupon.client_promotion.name, 'commerce_name': commerce.name_commerce, 'promotion':coupon.promotion, 'code': coupon.client_promotion.code,
               'cod': coupon.client_promotion.email}

    message_html = get_template("email/codeqr_code_free.html").render(context)
    subject= "Hola " + coupon.client_promotion.name + ". Gracias por registrarte."
    message = get_template("email/codeqr_code_free.txt").render(context)

    send_email_hola(email=coupon.client_promotion.email,subject=subject,message=message,message_html=message_html)

def email_promotion_new(promotion):
    context = {'name': promotion.commerce.user.get_first_name(), 'promotion_name': promotion.promotion,
                'url': 'https://www.codipay.co' + reverse(viewname='codeqr_promotion_edit',
                                                          args=(promotion.commerce.id,promotion.id)) ,
                'url_promotion': 'https://www.codipay.co'+ reverse('codeqr_promotion_all')}

    message_html = get_template("email/codeqr_creation_program.html").render(context)
    message = get_template("email/codeqr_creation_program.txt").render(context)
    subject = "Felicidades " + promotion.commerce.user.get_first_name() + ". ¡Tu programa fue procesado con exito!."

    send_email_hola(email=promotion.commerce.user.email, subject=subject, message=message,message_html=message_html, user=promotion.commerce.user)

def email_promotion_cancel(promotion):
    context = {'name': promotion.commerce.user.get_first_name()}

    message_html = get_template("email/codeqr_promotion_cancel.html").render(context)
    message = get_template("email/codeqr_promotion_cancel.txt").render(context)
    subject = "Hola " + promotion.commerce.user.get_first_name() + ". Estás a punto de llevar tu negocio a otro nivel."

    send_email_hola(email=promotion.commerce.user.email, subject=subject, message=message,message_html=message_html,user=promotion.commerce.user)
