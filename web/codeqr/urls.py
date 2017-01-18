from django.conf.urls import include, url
from codeqr.views import *


urlpatterns = [
    #Logout URL

    url(r'^codigoqr/', CodigoQR.as_view(), name='codigo_qr'),
    url(r'^codigoqrclientes', CodigoQRclientes.as_view(), name='codigoqr_clientes'),
    url(r'^codigoqrcrear', CodigoQRcrear.as_view(), name='codigoqr_crear'),

]