from django.conf.urls import patterns, url
from pay.views import *
from django.contrib.auth.decorators import login_required

urlpatterns = [
    url(r'^plans/$', login_required(HomePayView.as_view()), name='pay_plans'),
    url(r'^crece/$', login_required(PayCrece), name='pay_end_crece'),
    url(r'^escala/$', login_required(PayEscala), name='pay_end_escala'),
    url(r'^inicia/$', login_required(PayInicia), name='pay_end_inicia'),
    url(r'^notifications/$', Notifications,name='pay_notifications'),
    url(r'^return/$', return_url,name='pay_return_url'),
    url(r'^cancel/$', cancel_return, name='pay_cancel_return'),
]

