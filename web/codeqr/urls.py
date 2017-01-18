from django.conf.urls import include, url
from codeqr.views import *


urlpatterns = [
    #Logout URL
    url(r'^commerce/', Commerce.as_view(), name='codeqr_commerce'),
    url(r'^promotion/', Promotion.as_view(), name='codeqr_promotion'),
    url(r'^client/', Commerce.as_view(), name='codigoqr_client'),

    url(r'^codigoqr/', CodigoQR.as_view(), name='codigo_qr'),
    url(r'^codigoqrcrear/', CodigoQRcrear.as_view(), name='codigoqr_crear'),

]