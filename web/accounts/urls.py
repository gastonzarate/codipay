from django.conf.urls import patterns, url
from rest_framework.urlpatterns import format_suffix_patterns
from accounts import views
from accounts.views import PerfilView
from django.contrib.auth.decorators import login_required



urlpatterns = [
    url(r'^users/me/$', login_required(views.MyUserMe.as_view())),
    url(r'^profile/$', login_required(PerfilView.as_view()), name='profile'),

]


urlpatterns = format_suffix_patterns(urlpatterns)
