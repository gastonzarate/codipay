from django.conf.urls import patterns, url
from accounts.views import PerfilView
from django.contrib.auth.decorators import login_required



urlpatterns = [
    url(r'^profile/$', login_required(PerfilView.as_view()), name='profile'),

]


