from django.http import JsonResponse
from share.models import  Active, Offer


def get_offers(request):
    pk_user_share  = request.GET.get('pk_user_share','')
    offers  =  Offer.objects.none()
    options = '<option value="" selected="selected">---------</option>'
    if pk_user_share:
        offers = Offer.objects.filter(user_share_id=pk_user_share, status=Active.objects.all().first())

    for offer in offers:
        options += '<option value="%s">%s</option>' %(offer._get_pk_val(), offer)

    reponse = {}
    reponse['offers'] = options

    return JsonResponse(reponse)