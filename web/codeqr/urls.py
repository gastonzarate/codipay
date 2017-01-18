from django.conf.urls import include, url
from codeqr.views import *


urlpatterns = [
    #Logout URL

    url(r'^commerce/new', CommerceNewForm.as_view(), name='codeqr_new_commerce'),
    url(r'^promotion/new', PromotionNewForm.as_view(), name='codeqr_promotion_new'),
    url(r'^promotion/finished/', FinishedPromotion, name='codeqr_promotion_finished'),
    url(r'^commerce/', CommerceView.as_view(), name='codeqr_commerce'),
    url(r'^promotion/', PromotionView.as_view(), name='codeqr_promotion'),
    url(r'^client/', ClientView.as_view(), name='codigoqr_client'),

    url(r'^codeqr/', CodigoQR.as_view(), name='code_qr'),

]