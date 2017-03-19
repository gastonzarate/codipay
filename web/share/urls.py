from django.conf.urls import include, url
from share.views import *
from django.contrib.auth.decorators import login_required
from share.ajax import get_promotions

urlpatterns = [
    #Logout URL
    # url(r'^client/verified/email/$', TemplateView.as_view(template_name='codeqr_client_confirm_email.html'), name='codeqr_client_verified'),
    url(r'^user/all$', login_required(UserShareAll.as_view()), name='share_user_all'),
    url(r'^offer/$', OfferAll.as_view(), name='share_offer'),
    url(r'^offer/active/(?P<pk_offer>\d{1,1000000})$', login_required(OfferActive), name='share_offer_active'),
    url(r'^offer/finished/(?P<pk_offer>\d{1,1000000})$', login_required(OfferFinished), name='share_offer_finished'),
    url(r'^offer/deleted/(?P<pk_offer>\d{1,1000000})$', login_required(OfferDeleted), name='share_offer_deleted'),


    url(r'^promotion/(\d{1,1000000})/(\d{1,1000000})', PromotionCouponObtained, name='share_promotion_obtained'),
    url(r'^promotion/check', login_required(PromotionCouponCheck), name='share_promotion_check'),
    url(r'^promotion/new/(\d{1,1000000})/(\d{1,1000000})', login_required(PromotionEditForm), name='share_promotion_edit'),
    url(r'^promotion/new/$', login_required(PromotionNewForm.as_view()), name='share_promotion_new'),
    url(r'^promotion/all/$', login_required(PromotionAllView.as_view()), name='share_promotion_all'),
    url(r'^promotion/terms/and/conditions/(?P<id_promotion>\d{1,1000000})$', TermsAndConditionsPromotion, name='share_promotion_tyc'),
    url(r'^promotion/preview/(?P<id_promotion>\d{1,1000000})$', login_required(ShowPreviewPromotionView), name='share_promotion__show_preview'),
    url(r'^promotion/preview/$', login_required(PreviewPromotionView.as_view()), name='share_promotion_preview'),
    url(r'^commerce/deleted/$', login_required(CommerceDeleted), name='share_user_deleted'),
    url(r'^commerce/new/$', login_required(CommerceNewForm.as_view()), name='share_user_new'),
    url(r'^commerce/edit/$', login_required(CommerceEditForm.as_view()), name='share_user_edit'),
    url(r'^client/unsubscribe/', ClientUnsubscribe, name='share_client_unsubscribe'),
    url(r'^client/verify/email/$', ClientVerifyEmail, name='share_client_verify_email'),
    url(r'^client/all/csv/$', login_required(ClientsDownloadCsv), name='share_download_csv'),
    url(r'^client/all/$', login_required(CouponAllView.as_view()), name='share_coupon_all'),
    url(r'^client/csv/(?P<id_promotion>\d{1,1000000})$', login_required(ClientsPromotionDownloadCsv), name='share_promotion_csv'),
    url(r'^client/$', login_required(CouponView.as_view()), name='share_coupon'),
    url(r'^metrics/$', login_required(MetricasView.as_view()), name='share_metrics'),
    url(r'^ajax/get_promotions/$', get_promotions, name='get_promotions'),
]