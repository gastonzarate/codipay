from django.conf.urls import include, url
from pagina.views import Plantillas2
from pagina.views import Plantilla1
from pagina.views import Plantilla2
from pagina.views import Plantilla3
from pagina.views import Plantilla4
from pagina.views import Plantilla5
from pagina.views import Plantilla6
from pagina.views import Plantilla7
from pagina.views import Plantilla8
from pagina.views import Plantilla9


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

]