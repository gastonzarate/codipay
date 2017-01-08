from django.conf.urls import include, url
from pagina.views import Plantillas2
urlpatterns = [
    #Logout URL
    url(r'^plantillas2/', Plantillas2.as_view(),name='plantillas2'),

]