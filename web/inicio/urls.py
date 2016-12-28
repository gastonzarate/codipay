from django.conf.urls import include, url
from django.contrib.auth.views import logout
from django.views.generic import TemplateView

urlpatterns = [
    #Logout URL
    url(r'^logout/$',logout,{'next_page': '/'},name="user-logout"),
    url(r'^login/$', TemplateView.as_view(template_name='login.html'), name='login'),
    url(r'', include('social_django.urls', namespace='social')),

]
