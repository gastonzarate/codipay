from django.conf.urls import include, url
from landingpage.views import *


urlpatterns = [
    #Logout URL
    url(r'^plantillas/', Plantillas.as_view(),name='plantillas'),
    url(r'^vistaprevia/', VistaPrevia, name='plantilla_vista_previa'),
    url(r'^codigoqr/', CodigoQR.as_view(), name='codigo_qr'),
    url(r'^codigoqrclientes', CodigoQRclientes.as_view(), name='codigoqr_clientes'),
    url(r'^editar/', Editor, name='plantilla_editar'),
]