from django.conf.urls import patterns, url
from pay.views import *
from django.contrib.auth.decorators import login_required

urlpatterns = [
    url(r'^plans/$', login_required(HomePayView.as_view()), name='pay_plans'),
    url(r'^endcrece$', login_required(HomePayEndCreceView.as_view()), name='pay_end_crece'),
    url(r'^endescala$', login_required(HomePayEndEscalaView.as_view()), name='pay_end_escala'),
]
