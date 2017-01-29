from django.conf.urls import include, url
from home.views import *
from django.contrib import admin
from django.contrib.auth.views import password_reset, password_reset_done, password_reset_confirm,password_reset_complete,logout

admin.autodiscover()

urlpatterns = [
    url(r'^logout/$', logout, {'next_page': '/'}, name="logout_page"),
    url(r'^signup/$', SignupView.as_view(), name='signup_page'),
    url(r'^terms/and/conditions/$', TermsAndConditionsView.as_view(), name='terms_and_conditions'),
    url(r'^privaty/policy/$', PrivatyPolicyView.as_view(), name='privaty_policy'),

    url(r'^signup/email_sent/$', SignupEmailSentView.as_view(), name='signup_email_sent_page'),
    url(r'^signup/verify/$', SignupVerifyView.as_view(), name='signup_verify'),
    url(r'^signup/verified/$', SignupVerifiedView.as_view(), name='signup_verified_page'),
    url(r'^signup/not_verified/$', SignupNotVerifiedView.as_view(), name='signup_not_verified_page'),
    url(r'^accounts/login/$', LoginView.as_view(), name='login_page'),
    #url(r'^logout/$', 'django.contrib.auth.views.logout',  {'next_page': '/successfully_logged_out/'}),
    url(r'^password/reset/$', password_reset,{'template_name':'home_password_reset.html',
                                              'html_email_template_name':'home_email_reset_password.html',
                                              'subject_template_name':'home_email_reset_password_subject.txt',
                                              }, name='password_reset_page'),
    url(r'^password/reset/done/$', password_reset_done,{'template_name':'home_password_reset_email_sent.html'},name='password_reset_done'),
    url(r'^password/reset/(?P<uidb64>[0-9A-Za-z_\-]+)/(?P<token>.+)/$', password_reset_confirm,
        {'template_name': 'home_password_reset_verified.html'}, name='password_reset_confirm'),
    url(r'^password/reset/complete/$', password_reset_complete, {'template_name': 'home_password_reset_success.html'},
        name='password_reset_complete'),
    url(r'', include('social_django.urls', namespace='social')),

]
