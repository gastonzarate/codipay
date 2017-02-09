from django.conf.urls import patterns, url
from pay.views import *
from django.contrib.auth.decorators import login_required

urlpatterns = [

    url(r'^payment/$', buy_my_item,name='pay_payment'),
    url(r'^return/$', return_url_premium, name='pay_return_url_premium'),
    url(r'^cancel/$', cancel_return_premium, name='pay_cancel_return_premium'),
    url(r'^test/crece$', TemplateView.as_view(template_name='pay_test.html'), name='pay_cancel_return'),
    url(r'^plans/$', login_required(HomePayView.as_view()), name='pay_plans'),

    # url(r'^prueba/$', login_required(PayPrueba), name='pay_end_inicia'),
    # url(r'^inicia/$', login_required(PayInicia), name='pay_end_crece'),
    # url(r'^crece/$', login_required(PayCrece), name='pay_end_escala'),
    # url(r'^notifications/$', Notifications,name='pay_notifications'),
    # url(r'^notifications/test/$', NotificationsTest, name='pay_notifications_test'),
    # url(r'^return/inicia/$', return_url_inicia,name='pay_return_url_inicia'),
    # url(r'^return/crece/$', return_url_crece,name='pay_return_url_crece'),
    # url(r'^cancel/inicia/$', cancel_return_inicia, name='pay_cancel_return_inicia'),
    # url(r'^cancel/crece/$', cancel_return_crece, name='pay_cancel_return_crece'),
]

