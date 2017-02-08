from django.http import Http404
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.template import Context
from django.template.loader import get_template
from django.utils.datetime_safe import date, datetime
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import TemplateView
from home.functions import variablesDashboard
import os
from django.core.urlresolvers import reverse
from paypal.standard.forms import PayPalPaymentsForm
from paypal.standard.models import ST_PP_COMPLETED
from paypal.standard.ipn.signals import valid_ipn_received
from paypal.pro.views import PayPalPro
from accounts.models import MyUser
from accounts.models import Plan

# Create your views here.
from pay.emails import email_suscription_premium, email_sucription_cancel,email_content_free_plan,email_support_free_user
from pay.models import Customer, SubscrCancel,SubscrSignup,SubscrEot


class HomePayView(TemplateView):
    template_name = 'pay_plans.html'

    def get_context_data(self, **kwargs):
        context = super(HomePayView, self).get_context_data(**kwargs)
        user = self.request.user
        context = variablesDashboard(context, user)

        return context



def nvp_handler(nvp):
    # This is passed a PayPalNVP object when payment succeeds.
    # This should do something useful!
    nvp.user = Plan.objects.get(name='Crece')

def buy_my_item(request):
    item = {"amt": "1.00",
            "paymentrequest_0_amt": "1.00",  # amount to charge for item
            "inv": "inventory",         # unique tracking variable paypal
            "custom": request.user.username,       # custom tracking variable for you
            "cancelurl": "http://www.codipay.co" + reverse('pay_cancel_return_premium'),  # Express checkout cancel url
            "returnurl": "http://www.codipay.co" + reverse('pay_return_url_premium'),}  # Express checkout return url

    ppp = PayPalPro(
              item=item,                            # what you're selling
              payment_template="pay_payment.html",      # template name for payment
              confirm_template="pay_confirmation.html", # template name for confirmation
              success_url=reverse('pay_return_url_premium'),              # redirect location after success
              nvp_handler=nvp_handler)
    return ppp(request)

@csrf_exempt
def return_url_premium(request):
    return render(request,'pay_premium_ok',{})

def cancel_return_premium(request):
    return render(request,'pay_plans',{})





# def PayInicia(request):
#     user = request.user
#     context = {}
#     context = variablesDashboard(context, user)
#
#     # What you want the button to do.
#     paypal_dict = {
#         "cmd": "_xclick-subscriptions",
#         "business": os.environ.get('PAYPAL_EMAIL'),
#         "a3": "0.01",  # monthly price
#         "p3": 1,  # duration of each unit (depends on unit)
#         "t3": "M",  # duration unit ("M for Month")
#         "src": "1",  # make payments recur
#         "sra": "1",  # reattempt payment on payment error
#         "no_note": "1",  # remove extra notes (optional)
#         "item_name": "Inicia",
#         "notify_url": "http://www.codipay.co/pay/notifications",
#         "return_url": "http://www.codipay.co" + reverse('pay_return_url_inicia'),
#         "cancel_return": "http://www.codipay.co" + reverse('pay_cancel_return_inicia'),
#         "custom": user.id
#     }
#
#     # Create the instance.
#     form = PayPalPaymentsForm(initial=paypal_dict, button_type="subscribe")
#     context["form"]= form
#     return render(request, "pay_end_inicia.html", context)
#
# def PayCrece(request):
#     user = request.user
#     context = {}
#     context = variablesDashboard(context, user)
#
#     # What you want the button to do.
#     paypal_dict = {
#         "cmd": "_xclick-subscriptions",
#         "business": os.environ.get('PAYPAL_EMAIL'),
#         "a3": "49",  # monthly price
#         "p3": 1,  # duration of each unit (depends on unit)
#         "t3": "M",  # duration unit ("M for Month")
#         "src": "1",  # make payments recur
#         "sra": "1",  # reattempt payment on payment error
#         "no_note": "1",  # remove extra notes (optional)
#         "item_name": "Escala",
#         "notify_url": "http://www.codipay.co" + reverse('pay_notifications'),
#         "return_url": "http://www.codipay.co" + reverse('pay_return_url_crece'),
#         "cancel_return": "http://www.codipay.co" + reverse('pay_cancel_return_crece'),
#         "custom": user.id
#     }
#
#     # Create the instance.
#     form = PayPalPaymentsForm(initial=paypal_dict, button_type="subscribe")
#     context["form"]= form
#     return render(request, "pay_end_crece.html", context)
#
#
# def NotificationsTest(sender, **kwargs):
#     ipn_obj = sender.POST
#     if ipn_obj['payment_status'] == ST_PP_COMPLETED:
#         # WARNING !
#         # Check that the receiver email is the same we previously
#         # set on the business field request. (The user could tamper
#         # with those fields on payment form before send it to PayPal)
#
#         if ipn_obj['receiver_email'] != os.environ.get('PAYPAL_EMAIL'):
#             # Not a valid payment
#             raise Http404
#
#         # ALSO: for the same reason, you need to check the amount
#         # received etc. are all what you expect.
#         if ipn_obj['item_name'] != "Crece":
#             if ipn_obj['item_name'] != "Inicia":
#                 raise Http404
#
#         if ipn_obj['item_name'] == "Crece" and ipn_obj['mc_gross'] != "49" and ipn_obj['mc_currency'] != "USD":
#             raise Http404
#
#         if ipn_obj['item_name'] == "Inicia" and ipn_obj['mc_gross'] != "7" and ipn_obj['mc_currency'] != "USD":
#             raise Http404
#
#
#         # Undertake some action depending upon `ipn_obj`.
#
#         # Find to user
#         user_id = ipn_obj['custom']
#         user = MyUser.objects.get(id=user_id)
#
#         #Suscription acepted
#         if ipn_obj['txn_type'] == "subscr_signup":
#             # Find to plan
#             plan = Plan.objects.get(name=ipn_obj['item_name'])
#             user.plan = plan
#             user.save()
#
#             customer = Customer.objects.filter(user=user)
#             if len(customer)==0:
#                 customer = Customer(user=user,txn_id=ipn_obj['txn_id'],subscr_id=ipn_obj['subscr_id'],subscr_date=datetime.now(),
#                                     subscr_status=SubscrSignup.objects.all().first())
#             else:
#                 customer = customer.first()
#                 customer.tnx_id =  ipn_obj['txn_id']
#                 customer.subscr_id = ipn_obj['subscr_id']
#                 customer.subscr_date = datetime.now()
#                 customer.subscr_status = SubscrSignup.objects.all().first()
#             customer.save()
#
#             email_suscription_premium(user)
#             email_sucription_cancel(user)
#             email_content_free_plan(user)
#             email_support_free_user(user)
#
#         #Suscription expired
#         elif ipn_obj['txn_type'] == "subscr_eot":
#             pass
#         #Subscription canceled
#         elif ipn_obj['txn_type'] == "subscr_cancel":
#             customer = Customer.objects.get(user=user)
#             customer.subscr_status = SubscrCancel.objects.all().first()
#             customer.subscr_date = ipn_obj['subscr_date']
#             customer.save()
#
#             user.plan = Plan.objects.get(name="Inicia")
#             user.save()
#
#             email_sucription_cancel(user)
#
#     else:
#         raise Http404
#
#     render(sender,'pay_plans.html')
#
#
# def Notifications(sender, **kwargs):
#     ipn_obj = sender
#     if ipn_obj.payment_status == ST_PP_COMPLETED:
#         # WARNING !
#         # Check that the receiver email is the same we previously
#         # set on the business field request. (The user could tamper
#         # with those fields on payment form before send it to PayPal)
#         if ipn_obj.receiver_email != os.environ.get('PAYPAL_EMAIL'):
#             # Not a valid payment
#             raise Http404
#
#         # ALSO: for the same reason, you need to check the amount
#         # received etc. are all what you expect.
#         if ipn_obj.item_name != "Crece":
#             if ipn_obj.item_name != "Inicia":
#                 raise Http404
#
#         if ipn_obj.item_name == "Crece" and ipn_obj.mc_gross != "49" and ipn_obj.mc_currency != "USD":
#             raise Http404
#
#         if ipn_obj.item_name == "Inicia" and ipn_obj.mc_gross != "7" and ipn_obj.mc_currency != "USD":
#             raise Http404
#
#         # Undertake some action depending upon `ipn_obj`.
#
#         # Find to user
#         user_id = ipn_obj.custom
#         user = MyUser.objects.get(id=user_id)
#
#         #Suscription acepted
#         if ipn_obj.txn_type == "subscr_signup":
#             # Find to plan
#             plan = Plan.objects.get(name=ipn_obj.item_name)
#             user.plan = plan
#             user.save()
#
#             customer = Customer.objects.filter(user=user)
#             if len(customer) == 0:
#                 customer = Customer(user=user,txn_id=ipn_obj.txn_id,subscr_id=ipn_obj.subscr_id,subscr_date=ipn_obj.subscr_date,
#                                     subscr_status=SubscrSignup.objects.all().first())
#             else:
#                 customer = customer.first()
#                 customer.tnx_id = ipn_obj.txn_id
#                 customer.subscr_id = ipn_obj.subscr_id
#                 customer.subscr_date = ipn_obj.subscr_date
#                 customer.subscr_status = SubscrSignup.objects.all().first()
#
#             customer.save()
#
#             email_suscription_premium(user)
#         #Suscription expired
#         elif ipn_obj.txn_type == "subscr_eot":
#             pass
#         #Subscription canceled
#         elif ipn_obj.txn_type == "subscr_cancel":
#             customer = Customer.objects.get(user=user)
#             customer.subscr_status = SubscrCancel.objects.all().first()
#             customer.subscr_date = ipn_obj.subscr_date
#             customer.save()
#
#             user.plan = Plan.objects.get(name="Inicia")
#             user.save()
#
#             email_sucription_cancel(user)
#     else:
#         raise Http404
#
#     valid_ipn_received.connect(Notifications)
#
#
# class PremiumView(TemplateView):
#     template_name = 'pay_premium_ok.html'
#
#     def get_context_data(self, **kwargs):
#         context = super(PremiumView, self).get_context_data(**kwargs)
#         user = self.request.user
#         #Code custom here
#         context['isactive'] = user.is_active
#         return context
#
# @csrf_exempt
# def return_url_inicia(request):
#     return HttpResponseRedirect(reverse('pay_return_url_inicia'))
#
# @csrf_exempt
# def return_url_crece(request):
#     return HttpResponseRedirect(reverse('pay_return_url_crece'))
#
# def cancel_return_inicia(request):
#     return HttpResponseRedirect(reverse('pay_cancel_return_inicia'))
#
# def cancel_return_crece(request):
#     return HttpResponseRedirect(reverse('pay_cancel_return_crece'))
#
# def PayPrueba(request):
#     user = request.user
#     user.plan = Plan.objects.get(name="Prueba")
#     user.save()
#     return HttpResponseRedirect(reverse('codeqr_commerce'))