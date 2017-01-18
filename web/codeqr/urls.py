from django.conf.urls import include, url
from codeqr.views import *


urlpatterns = [
    #Logout URL
    #url(r'^(\d)/', PromotionCuponForm.as_view(), name='codeqr_promotion_new'),
    url(r'^promotion/new', PromotionNewForm.as_view(), name='codeqr_promotion_new'),
    url(r'^promotion/finished/', FinishedPromotion, name='codeqr_promotion_finished'),
    url(r'^promotion/preview/', PreviewPromotionView.as_view(), name='codeqr_promotion_preview'),
    url(r'^commerce/new', CommerceNewForm.as_view(), name='codeqr_commerce_new'),
    url(r'^commerce/', CommerceView.as_view(), name='codeqr_commerce'),
    url(r'^promotion/', PromotionView.as_view(), name='codeqr_promotion'),
    url(r'^client/', ClientView.as_view(), name='codigoqr_client'),
]