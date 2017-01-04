from django.conf.urls import url,include
from campania.views import *

urlpatterns =[
    url(r'^$', CampaniaView.as_view(), name='campanias'),
    url(r'^detalle/', DetalleCampaniaView.as_view(),{'id' : '-1'} ,name='campania_detalle'),
    url(r'^crear/', CrearCampaniaForm.as_view(), {'id': '-1'}, name='campania_crear'),

]