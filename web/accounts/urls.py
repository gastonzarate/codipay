from django.conf.urls import patterns, url
from rest_framework.urlpatterns import format_suffix_patterns
from accounts import views
from accounts.views import PerfilView


urlpatterns = [
    url(r'^users/me/$', views.MyUserMe.as_view()),
    url(r'^profile/$', PerfilView.as_view(), name='profile'),

]


urlpatterns = format_suffix_patterns(urlpatterns)
