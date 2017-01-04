from django.conf.urls import patterns, url
from pago.views import HomePagoView

urlpatterns = [
    url(r'^$', HomePagoView.as_view(), name='home_pago'),

]
