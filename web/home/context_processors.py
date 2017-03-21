from django.contrib.sites.shortcuts import get_current_site
from django.utils.functional import SimpleLazyObject


def dashboard(request):
    user = request.user

    if user.is_autenticathed:

        return {
            'nombre_completo': user.get_full_name(),
            'nombre' : user.get_first_name(),
            'foto': user.photo_url(),
            'plan': user.get_name_plan(),
            'plan_inicia': (user.plan != None and user.plan.isInicia())
        }
    else :
        return {}


def site(request):
    site = SimpleLazyObject(lambda: get_current_site(request))
    protocol = 'https' if request.is_secure() else 'http'

    return {
        'site': site,
        'site_root': SimpleLazyObject(lambda: "{0}://{1}".format(protocol, site.domain)),
    }