from django.conf.urls import include, url
from codeqr.views import *


urlpatterns = [
    #Logout URL
    url(r'^(\d)/(\d)', PromotionCouponForm, name='codeqr_promotion_client'),
    url(r'^promotion/(\d)/(\d)', PromotionCouponObtained, name='codeqr_promotion_obtained'),
    url(r'^promotion/check', PromotionNewForm.as_view(), name='codeqr_promotion_check'),
    url(r'^promotion/new', PromotionNewForm.as_view(), name='codeqr_promotion_new'),
    url(r'^promotion/finished/', FinishedPromotion, name='codeqr_promotion_finished'),
    url(r'^promotion/preview/', PreviewPromotionView.as_view(), name='codeqr_promotion_preview'),
    url(r'^commerce/new', CommerceNewForm.as_view(), name='codeqr_commerce_new'),
    url(r'^commerce/edit', CommerceEditForm.as_view(), name='codeqr_commerce_edit'),
    url(r'^commerce/', CommerceView.as_view(), name='codeqr_commerce'),
    url(r'^promotion/', PromotionView.as_view(), name='codeqr_promotion'),
    url(r'^client/', CouponView.as_view(), name='codeqr_coupon'),
]