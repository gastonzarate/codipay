from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import TemplateView
from home.functions import variablesDashboard
from accounts.models import Plan

import mercadopago
import json


class HomePayView(TemplateView):
    template_name = 'pay_plans.html'

    def get_context_data(self, **kwargs):
        context = super(HomePayView, self).get_context_data(**kwargs)
        user = self.request.user
        context = variablesDashboard(context, user)

        return context




@csrf_exempt
def buy_my_item(request):
    mp = mercadopago.MP("TEST-3761354172957919-012118-169105b73ddca5dcc714f2e79c96e5e4__LA_LD__-128936919")
    payment = mp.post("/v1/payments", {
        "transaction_amount": 1,
        "token": request.POST.get('token',''),
        "description": "Crece",
        "installments": 1,
        "payment_method_id": "visa",
        "payer": {
            "email": "test_user_19653727@testuser.com"
        }
    });
    json.dumps(payment, indent=4)

    return render(request,'pay_payment.html')


@csrf_exempt
def return_url_premium(request):
    return render(request,'pay_premium_ok',{})


@csrf_exempt
def cancel_return_premium(request):
    return render(request,'pay_plans',{})





#
# def PayPrueba(request):
#     user = request.user
#     user.plan = Plan.objects.get(name="Prueba")
#     user.save()
#     return HttpResponseRedirect(reverse('codeqr_commerce'))