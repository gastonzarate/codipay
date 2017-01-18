from django.conf.urls import include, url
from ebook.views import ebook

urlpatterns = [
    #Logout URL
    url(r'^$', ebook,name='ebook'),

]