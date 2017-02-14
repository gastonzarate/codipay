from django.core.urlresolvers import reverse
from django.http import HttpResponseRedirect


def variablesDashboard(context,user):
    if user.customer != None and user.customer.is_finish():
        user.set_plan_prueba()
        user.save()

    context['nombre_completo'] = user.get_full_name()
    context['nombre'] = user.get_first_name()
    context['foto'] = user.photo_url()
    context['plan'] = user.get_name_plan()
    context['plan_inicia'] = (user.plan != None and user.plan.isInicia())
    return context

def verify_user(user):
    if user.email == None or len(user.email) < 3:
        return False
