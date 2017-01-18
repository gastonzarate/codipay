from django.conf.urls import url,include
from campania.views import *

urlpatterns =[
    url(r'^$', CampaniaView.as_view(), name='campanias'),
    url(r'^detalle/', DetalleCampaniaView.as_view(),name='campania_detalle'),
    url(r'^crear/', CrearCampaniaForm.as_view(), name='campania_crear'),
    url(r'^vistaprevia/', VistaPreviaCampania.as_view(), name='campania_vista_previa'),
    url(r'^publica/', PublicaCampania.as_view(), name='campania_publica'),
    url(r'^estadisticas/', EstadisticasCampaniaView.as_view(), name='campania_estadisticas'),
    url(r'^mislanding/', LandingsCampaniaView.as_view(), name='mis_landing_pages'),
    url(r'^mivistaprevia/', PopupCampaniaView.as_view(), name='campania_popup'),
    url(r'^personalizarbtn/', CampaniaPersonalizarBoton.as_view(), name='campania_personalizar'),

]