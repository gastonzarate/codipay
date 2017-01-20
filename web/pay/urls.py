from django.conf.urls import patterns, url
from pay.views import HomePagoView
from django.contrib.auth.decorators import login_required

urlpatterns = [
    url(r'^$', login_required(HomePagoView.as_view()), name='home_pago'),

]
