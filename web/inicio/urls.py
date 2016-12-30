from django.conf.urls import include, url
from django.contrib.auth.views import logout
from django.views.generic import TemplateView
from inicio.views import *

urlpatterns = [
    #Logout URL
    url(r'^logout/$',logout,{'next_page': '/'},name="user-logout"),
    url(r'^login/$', TemplateView.as_view(template_name='inicio_login.html'), name='login'),
    url(r'^api/accounts/', include('accounts.urls')),
    url(r'^api/accounts/', include('authemail.urls')),
    url(r'^landing/$', LandingView.as_view(), name='landing_page'),
    url(r'^signup/$', SignupView.as_view(), name='signup_page'),
    url(r'^signup/email_sent/$', SignupEmailSentView.as_view(),name='signup_email_sent_page'),
    url(r'^signup/verify/$', SignupVerifyView.as_view()),
    url(r'^signup/verified/$', SignupVerifiedView.as_view(),name='signup_verified_page'),
    url(r'^signup/not_verified/$', SignupNotVerifiedView.as_view(),name='signup_not_verified_page'),
    url(r'^login/$', LoginView.as_view(), name='login_page'),
    url(r'^home/$', HomeView.as_view(), name='home_page'),
    url(r'^logout/$', LogoutView.as_view(), name='logout_page'),
    url(r'^password/reset/$', PasswordResetView.as_view(),name='password_reset_page'),
    url(r'^password/reset/email_sent/$',PasswordResetEmailSentView.as_view(),name='password_reset_email_sent_page'),
    url(r'^password/reset/verify/$', PasswordResetVerifyView.as_view()),
    url(r'^password/reset/verified/$',PasswordResetVerifiedView.as_view(),name='password_reset_verified_page'),
    url(r'^password/reset/not_verified/$', PasswordResetNotVerifiedView.as_view(),name='password_reset_not_verified_page'),
    url(r'^password/reset/success/$', PasswordResetSuccessView.as_view(),name='password_reset_success'),
    url(r'^password/change/$', PasswordChangeView.as_view(),name='password_change_page'),
    url(r'', include('social_django.urls', namespace='social')),

]
