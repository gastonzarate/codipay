from django.conf.urls import include, url
from codeqr.views import *
from django.contrib.auth.decorators import login_required
from codeqr.ajax import get_promotions

urlpatterns = [
    #Logout URL
    # url(r'^client/verified/email/$', TemplateView.as_view(template_name='codeqr_client_confirm_email.html'), name='codeqr_client_verified'),
    url(r'^promotion/(\d{1,1000000})/(\d{1,1000000})', PromotionCouponObtained, name='codeqr_promotion_obtained'),
    url(r'^promotion/check', login_required(PromotionCouponCheck), name='codeqr_promotion_check'),
    url(r'^promotion/new/(\d{1,1000000})/(\d{1,1000000})', login_required(PromotionEditForm), name='codeqr_promotion_edit'),
    url(r'^promotion/new/$', login_required(PromotionNewForm.as_view()), name='codeqr_promotion_new'),
    url(r'^promotion/all/$', login_required(PromotionAllView.as_view()), name='codeqr_promotion_all'),
    url(r'^promotion/terms/and/conditions/(?P<id_promotion>\d{1,1000000})$', TermsAndConditionsPromotion, name='codeqr_promotion_tyc'),
    url(r'^promotion/active/$', login_required(ActivePromotion), name='codeqr_promotion_active'),
    url(r'^promotion/finished/$', login_required(FinishedPromotion), name='codeqr_promotion_finished'),
    url(r'^promotion/deleted/$', login_required(DeletedPromotion), name='codeqr_promotion_deleted'),
    url(r'^promotion/preview/(?P<id_promotion>\d{1,1000000})$', login_required(ShowPreviewPromotionView), name='codeqr_promotion__show_preview'),
    url(r'^promotion/preview/$', login_required(PreviewPromotionView.as_view()), name='codeqr_promotion_preview'),
    url(r'^commerce/deleted/$', login_required(CommerceDeleted), name='codeqr_commerce_deleted'),
    url(r'^commerce/new/$', login_required(CommerceNewForm.as_view()), name='codeqr_commerce_new'),
    url(r'^commerce/edit/$', login_required(CommerceEditForm.as_view()), name='codeqr_commerce_edit'),
    url(r'^commerce/$', login_required(CommerceView.as_view()), name='codeqr_commerce'),
    url(r'^promotion/$', PromotionView.as_view(), name='codeqr_promotion'),
    url(r'^client/unsubscribe/', ClientUnsubscribe, name='codeqr_client_unsubscribe'),
    url(r'^client/verify/email/$', ClientVerifyEmail, name='codeqr_client_verify_email'),
    url(r'^client/all/csv/$', login_required(ClientsDownloadCsv), name='codeqr_download_csv'),
    url(r'^client/all/$', login_required(CouponAllView.as_view()), name='codeqr_coupon_all'),
    url(r'^client/csv/(?P<id_promotion>\d{1,1000000})$', login_required(ClientsPromotionDownloadCsv), name='codeqr_promotion_csv'),
    url(r'^client/$', login_required(CouponView.as_view()), name='codeqr_coupon'),
    url(r'^metrics/$', login_required(MetricasView.as_view()), name='codeqr_metrics'),
    url(r'^ajax/get_promotions/$', get_promotions, name='get_promotions'),
]