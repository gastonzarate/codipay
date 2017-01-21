from django.http import JsonResponse
from codeqr.models import Promotion

def get_promotions(request):
    commerce_id = request.GET.get('commerce_id','')
    promotions =  Promotion.objects.none()
    options = '<option value="" selected="selected">---------</option>'
    if commerce_id:
        promotions = Promotion.objects.filter(commerce_id=commerce_id)

    for promotion in promotions:
        options += '<option value="%s">%s</option>' %(promotion.pk, promotion.promotion)

    reponse = {}
    reponse['promotions'] = options

    return JsonResponse(reponse)