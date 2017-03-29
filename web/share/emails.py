from django.contrib.sites.models import Site
from django.core.urlresolvers import reverse
from django.template.loader import get_template
from home.emails import send_email_hola

def email_confirm_email(coupon,user_share,code):
    url = Site.objects.get_current().domain + reverse('share_client_verify_email') + '?code=' + str(code.code)

    context = {'name':coupon.get_client_offer().get_name(), 'user_share_name': user_share.get_name(),
               'url':url,'cod':coupon.get_client_offer().get_email()}

    message_html = get_template("email/share_confirm_email.html").render(context)
    subject= "Hola " + coupon.get_client_offer().get_name() + ". Por favor verifica tu correo."
    message = get_template("email/share_confirm_email.txt").render(context)

    send_email_hola(email=coupon.get_client_offer().get_email(),subject=subject,message=message,message_html=message_html,
                    from_email=user_share.get_name())

def email_premium(coupon,user_share):
    context = {'user_name':coupon.get_client_promotion().get_name(), 'user_share_name': user_share.get_name(),
               'promotion':coupon.get_offer(), 'code': coupon.get_client_offer().get_code().upper(),
               'cod': coupon.get_client_offer().get_email()}

    message_html = get_template("email/share_code_premium.html").render(context)
    subject= "Hola " + coupon.get_client_offer().get_name() + ". Gracias por registrarte."
    message = get_template("email/share_code_premium.txt").render(context)

    send_email_hola(email=coupon.get_client_offer().get_email(),subject=subject,message=message,message_html=message_html,
                    from_email=user_share.get_name())

def email_free(coupon,user_share):
    context = {'user_name': coupon.get_client_offer().get_name(), 'commerce_name': user_share.get_name(), 'promotion':coupon.get_offer(),
               'code': coupon.get_client_offer().get_code(), 'cod': coupon.get_client_offer().get_email()}

    message_html = get_template("email/share_code_free.html").render(context)
    subject= "Hola " + coupon.get_client_offer().get_name() + ". Gracias por registrarte."
    message = get_template("email/share_code_free.txt").render(context)

    send_email_hola(email=coupon.get_client_offer().get_email(),subject=subject,message=message,message_html=message_html)

