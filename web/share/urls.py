from django.conf.urls import  url
from share.views import *
from django.contrib.auth.decorators import login_required
from share.ajax import get_offers

urlpatterns = [
    #Logout URL
    # url(r'^client/verified/email/$', TemplateView.as_view(template_name='share_client_confirm_email.html'), name='codeqr_client_verified'),
    url(r'^user/all$', login_required(UserShareAll.as_view()), name='share_user_all'),
    url(r'^user/new/$', login_required(UserShareNew.as_view()), name='share_user_new'),
    url(r'^user/edit/(?P<pk_user_share>\d{1,1000000})/$', login_required(UserShareEdit.as_view()),name='share_user_edit'),
    url(r'^user/deleted/(?P<pk_user_share>\d{1,1000000})$', login_required(UserShareDeleted), name='share_user_deleted'),

    url(r'^offer/list/(?P<pk_user_share>\d{1,1000000})/$', login_required(OfferList), name='share_offer_list'),
    url(r'^offer/edit/(?P<pk_offer>\d{1,1000000})/', login_required(OfferEdit), name='share_offer_edit'),
    url(r'^offer/active/(?P<pk_offer>\d{1,1000000})$', login_required(OfferActive), name='share_offer_active'),
    url(r'^offer/finished/(?P<pk_offer>\d{1,1000000})$', login_required(OfferFinished), name='share_offer_finished'),
    url(r'^offer/deleted/(?P<pk_offer>\d{1,1000000})$', login_required(OfferDeleted), name='share_offer_deleted'),
    url(r'^offer/(?P<pk_offer>\d{1,1000000})', OfferCouponObtained, name='share_offer_obtained'),
    url(r'^offer/terms/and/conditions/(?P<id_promotion>\d{1,1000000})$', TermsAndConditionsPromotion, name='share_offer_tyc'),
    url(r'^offer/preview/(?P<pk_offer>\d{1,1000000})$', login_required(ShowPreviewOffer), name='share_offer_show_preview'),
    url(r'^offer/new/$', login_required(OfferNew.as_view()), name='share_offer_new'),
    url(r'^offer/check/', login_required(PromotionCouponCheck), name='share_offer_check'),
    url(r'^offer/all/$', login_required(OfferAll.as_view()), name='share_offer_all'),
    url(r'^offer/preview/$', login_required(OfferPreview.as_view()), name='share_offer_preview'),

    url(r'^client/unsubscribe/', ClientUnsubscribe, name='share_client_unsubscribe'),
    url(r'^client/verify/email/$', ClientVerifyEmail, name='share_client_verify_email'),
    url(r'^client/all/csv/$', login_required(ClientsDownloadCsv), name='share_download_csv'),
    url(r'^client/all/$', login_required(CouponAll.as_view()), name='share_coupon_all'),
    url(r'^client/csv/(?P<pk_offer>\d{1,1000000})/$', login_required(ClientsOfferDownloadCsv), name='share_offer_csv'),
    url(r'^client/(?P<pk_offer>\d{1,1000000})/$', login_required(CouponsOffer.as_view()), name='share_coupon'),
    url(r'^metrics/$', login_required(MetricasView.as_view()), name='share_metrics'),
    url(r'^ajax/get_offers/$', get_offers, name='get_offers'),
]