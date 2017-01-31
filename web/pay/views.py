from django.http import Http404
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.template import Context
from django.template.loader import get_template
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import TemplateView
from home.functions import variablesDashboard, send_email
import os
from django.core.urlresolvers import reverse
from paypal.standard.forms import PayPalPaymentsForm
from paypal.standard.models import ST_PP_COMPLETED
from paypal.standard.ipn.signals import valid_ipn_received
from accounts.models import MyUser
from accounts.models import Plan

# Create your views here.
from pay.models import Customer, SubscrCancel,SubscrSignup,SubscrEot


class HomePayView(TemplateView):
    template_name = 'pay_plans.html'

    def get_context_data(self, **kwargs):
        context = super(HomePayView, self).get_context_data(**kwargs)
        user = self.request.user
        context = variablesDashboard(context, user)

        return context



def PayCrece(request):
    user = request.user
    context = {}
    context = variablesDashboard(context, user)

    # What you want the button to do.
    paypal_dict = {
        "cmd": "_xclick-subscriptions",
        "business": os.environ.get('PAYPAL_EMAIL'),
        "a3": "9",  # monthly price
        "p3": 1,  # duration of each unit (depends on unit)
        "t3": "M",  # duration unit ("M for Month")
        "src": "1",  # make payments recur
        "sra": "1",  # reattempt payment on payment error
        "no_note": "1",  # remove extra notes (optional)
        "item_name": "CRECE",
        "notify_url": "http://www.codipay.co/pay/notifications",
        "return_url": "http://www.codipay.co" + reverse('pay_return_url'),
        "cancel_return": "http://www.codipay.co" + reverse('pay_cancel_return'),
        "custom": user.username
    }

    # Create the instance.
    form = PayPalPaymentsForm(initial=paypal_dict, button_type="subscribe")
    context["form"]= form
    return render(request, "pay_end_crece.html", context)

def PayEscala(request):
    user = request.user
    context = {}
    context = variablesDashboard(context, user)

    # What you want the button to do.
    paypal_dict = {
        "cmd": "_xclick-subscriptions",
        "business": os.environ.get('PAYPAL_EMAIL'),
        "a3": "49",  # monthly price
        "p3": 1,  # duration of each unit (depends on unit)
        "t3": "M",  # duration unit ("M for Month")
        "src": "1",  # make payments recur
        "sra": "1",  # reattempt payment on payment error
        "no_note": "1",  # remove extra notes (optional)
        "item_name": "ESCALA",
        "notify_url": "http://www.codipay.co" + reverse('pay_notifications'),
        "return_url": "http://www.codipay.co" + reverse('pay_return_url'),
        "cancel_return": "http://www.codipay.co" + reverse('pay_cancel_return'),
        "custom": user.username
    }

    # Create the instance.
    form = PayPalPaymentsForm(initial=paypal_dict, button_type="subscribe")
    context["form"]= form
    return render(request, "pay_end_escala.html", context)


def NotificationsTest(sender, **kwargs):
    ipn_obj = sender.POST
    if ipn_obj['payment_status'] == ST_PP_COMPLETED:
        # WARNING !
        # Check that the receiver email is the same we previously
        # set on the business field request. (The user could tamper
        # with those fields on payment form before send it to PayPal)
        if ipn_obj['receiver_email'] != os.environ.get('PAYPAL_EMAIL'):
            # Not a valid payment
            raise Http404

        # ALSO: for the same reason, you need to check the amount
        # received etc. are all what you expect.
        if ipn_obj['item_name'] == "ESCALA" and ipn_obj['mc_gross'] != "49" and ipn_obj['mc_currency'] != "USD":
            raise Http404

        if ipn_obj['item_name'] == "CRECE" and ipn_obj['mc_gross'] != "7" and ipn_obj['mc_currency'] != "USD":
            raise Http404

        if ipn_obj['item_name'] != "CRECE" or ipn_obj['item_name'] != "CRECE":
            raise Http404
        # Undertake some action depending upon `ipn_obj`.

        # Find to user
        username = ipn_obj['custom']
        user = MyUser.objects.get(username=username)

        #Suscription acepted
        if ipn_obj['txn_type'] == "subscr_signup":
            # Find to plan
            plan = Plan.objects.get(name=ipn_obj['item_name'].lower().capitalize())
            user.plan = plan
            user.save()

            customer = Customer(user=user,txn_id=ipn_obj['txn_id'],subscr_id=ipn_obj['subscr_id'],subscr_date=ipn_obj['subscr_date'],
                                subscr_status=SubscrSignup.objects.all().first())
            customer.save()

            mensaje = get_template("pay_email_premium.html").render(
                Context({'name': user.get_first_name(), 'url': 'http://www.codipay.co' + reverse('codeqr_promotion_new')}))
            asunto = "Hola " + user.get_first_name() + ". ¡Felicidades! Ahora tu cuenta es Premium."
            send_email(email=user.email, asunto=asunto, mensaje=mensaje)

        #Suscription expired
        elif ipn_obj['txn_type'] == "subscr_eot":
            pass
        #Subscription canceled
        elif ipn_obj['txn_type'] == "subscr_cancel":
            customer = Customer.objects.get(user=user)
            customer.subscr_status = SubscrCancel.objects.all().first()
            customer.subscr_date = ipn_obj['subscr_date']
            customer.save()

            user.plan = Plan.objects.get(name="Inicia")
            user.save()

            mensaje = get_template("pay_email_premium.html").render(
                Context({'name': user.get_first_name(), 'url': 'http://www.codipay.co' + reverse('codeqr_promotion_new')}))
            asunto = "Hola " + user.get_first_name() + ". Estamos realmente tristes por tu partida ."
            send_email(email=user.email, asunto=asunto, mensaje=mensaje)
    else:
        raise Http404

    valid_ipn_received.connect(Notifications)


def Notifications(sender, **kwargs):
    ipn_obj = sender
    if ipn_obj.payment_status == ST_PP_COMPLETED:
        # WARNING !
        # Check that the receiver email is the same we previously
        # set on the business field request. (The user could tamper
        # with those fields on payment form before send it to PayPal)
        if ipn_obj.receiver_email != os.environ.get('PAYPAL_EMAIL'):
            # Not a valid payment
            raise Http404

        # ALSO: for the same reason, you need to check the amount
        # received etc. are all what you expect.
        if ipn_obj.item_name == "ESCALA" and ipn_obj.mc_gross != "49" and ipn_obj.mc_currency != "USD":
            raise Http404

        if ipn_obj.item_name == "CRECE" and ipn_obj.mc_gross != "7" and ipn_obj.mc_currency != "USD":
            raise Http404

        if ipn_obj.item_name != "CRECE" or ipn_obj.item_name != "CRECE":
            raise Http404
        # Undertake some action depending upon `ipn_obj`.

        # Find to user
        username = ipn_obj.custom
        user = MyUser.objects.get(username=username)

        #Suscription acepted
        if ipn_obj.txn_type == "subscr_signup":
            # Find to plan
            plan = Plan.objects.get(name=ipn_obj.item_name.lower().capitalize())
            user.plan = plan
            user.save()

            customer = Customer(user=user,txn_id=ipn_obj.txn_id,subscr_id=ipn_obj.subscr_id,subscr_date=ipn_obj.subscr_date,
                                subscr_status=SubscrSignup.objects.all().first())
            customer.save()

            mensaje = get_template("pay_email_premium.html").render(
                Context({'name': user.get_first_name(), 'url': 'http://www.codipay.co' + reverse('codeqr_promotion_new')}))
            asunto = "Hola " + user.get_first_name() + ". ¡Felicidades! Ahora tu cuenta es Premium."
            send_email(email=user.email, asunto=asunto, mensaje=mensaje)

        #Suscription expired
        elif ipn_obj.txn_type == "subscr_eot":
            pass
        #Subscription canceled
        elif ipn_obj.txn_type == "subscr_cancel":
            customer = Customer.objects.get(user=user)
            customer.subscr_status = SubscrCancel.objects.all().first()
            customer.subscr_date = ipn_obj.subscr_date
            customer.save()

            user.plan = Plan.objects.get(name="Inicia")
            user.save()

    else:
        raise Http404

    valid_ipn_received.connect(Notifications)



@csrf_exempt
def return_url(request):
    return HttpResponseRedirect(reverse('codeqr_metrics'))

def cancel_return(request):
    return HttpResponseRedirect(reverse('pay_plans'))

def PayInicia(request):
    user = request.user
    user.plan = Plan.objects.get(name="Inicia")
    user.save()
    return HttpResponseRedirect(reverse('codeqr_commerce'))