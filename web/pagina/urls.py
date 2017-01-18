from django.conf.urls import include, url
from pagina.views import *


urlpatterns = [
    #Logout URL
    url(r'^plantillas2/', Plantillas2.as_view(),name='plantillas2'),
    url(r'^plantilla1/', Plantilla1.as_view(), name='plantilla1'),
    url(r'^plantilla2/', Plantilla2.as_view(), name='plantilla2'),
    url(r'^plantilla3/', Plantilla3.as_view(), name='plantilla3'),
    url(r'^plantilla4/', Plantilla4.as_view(), name='plantilla4'),
    url(r'^plantilla5/', Plantilla5.as_view(), name='plantilla5'),
    url(r'^plantilla6/', Plantilla6.as_view(), name='plantilla6'),
    url(r'^plantilla7/', Plantilla7.as_view(), name='plantilla7'),
    url(r'^plantilla8/', Plantilla8.as_view(), name='plantilla8'),
    url(r'^plantilla9/', Plantilla9.as_view(), name='plantilla9'),
    url(r'^codigoqr/', CodigoQR.as_view(), name='codigo_qr'),
    url(r'^codigoqrclientes', CodigoQRclientes.as_view(), name='codigoqr_clientes'),
    url(r'^codigoqrcrear', CodigoQRcrear.as_view(), name='codigoqr_crear'),

]