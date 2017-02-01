from .base import *

#Google keys
SOCIAL_AUTH_GOOGLE_OAUTH2_KEY = os.environ.get('SOCIAL_AUTH_GOOGLE_OAUTH2_KEY')
SOCIAL_AUTH_GOOGLE_OAUTH2_SECRET = os.environ.get('SOCIAL_AUTH_GOOGLE_OAUTH2_SECRET')

#LinkedIn keys
SOCIAL_AUTH_LINKEDIN_OAUTH2_KEY = os.environ.get('SOCIAL_AUTH_LINKEDIN_OAUTH2_KEY')
SOCIAL_AUTH_LINKEDIN_OAUTH2_SECRET = os.environ.get('SOCIAL_AUTH_LINKEDIN_OAUTH2_SECRET')
# Add email to requested authorizations.
SOCIAL_AUTH_LINKEDIN_SCOPE = ['r_basicprofile', 'r_emailaddress', ...]
# Add the fields so they will be requested from linkedin.
SOCIAL_AUTH_LINKEDIN_FIELD_SELECTORS = ['email-address', 'headline', 'industry']
# Arrange to add the fields to UserSocialAuth.extra_data
SOCIAL_AUTH_LINKEDIN_EXTRA_DATA = [('firstName', 'first_name'),
                                   ('lastName', 'last_name'),
                                   ('emailAddress', 'email_address')]


INSTALLED_APPS += [
    #Debug
    'django_extensions',
    #Celery
    'djcelery',
]

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql_psycopg2',
        'NAME': os.environ.get('POSTGRES_DB'),
        'USER': os.environ.get('POSTGRES_USER'),
        'PASSWORD': os.environ.get('POSTGRES_PASSWORD'),
        'HOST': os.environ.get('DB_HOST'),
        'PORT': os.environ.get('DB_PORT'),
     }
}

AUTHENTICATION_BACKENDS = (
    # Facebook
    'social_core.backends.facebook.FacebookOAuth2',
    # Twitter
    'social_core.backends.twitter.TwitterOAuth',
    # Google
    'social_core.backends.google.GoogleOAuth2',
    # LinkedIn
    'social_core.backends.linkedin.LinkedinOAuth2',

    # Django
    'django.contrib.auth.backends.ModelBackend',

)


# DEFAULT_EMAIL_FROM = os.environ.get('DEFAULT_EMAIL_FROM')
# DEFAULT_EMAIL_BCC = ''
#
# EMAIL_HOST = os.environ.get('EMAIL_HOST')
# EMAIL_HOST_USER = os.environ.get('EMAIL_HOST_USER')
# EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_HOST_PASSWORD')
# EMAIL_PORT = os.environ.get('EMAIL_PORT')
# EMAIL_USE_TLS = os.environ.get('EMAIL_USE_TLS')=="True"
# EMAIL_USE_SSL = os.environ.get('EMAIL_USE_SSL')=="True"
# SERVER_EMAIL = os.environ.get('SERVER_EMAIL')
# EMAIL_BACKEND='django.core.mail.backends.smtp.EmailBackend'

DEFAULT_EMAIL_FROM = os.environ.get('DEFAULT_EMAIL_FROM_PROD')
DEFAULT_EMAIL_BCC = ''

EMAIL_HOST = os.environ.get('EMAIL_HOST_PROD')
EMAIL_HOST_USER = os.environ.get('EMAIL_HOST_USER_PROD')
EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_HOST_PASSWORD_PROD')
EMAIL_PORT = os.environ.get('EMAIL_PORT_PROD')
EMAIL_USE_TLS = os.environ.get('EMAIL_USE_TLS_PROD')=="True"
EMAIL_USE_SSL = os.environ.get('EMAIL_USE_SSL_PROD')=="True"
SERVER_EMAIL = os.environ.get('SERVER_EMAIL_PROD')
EMAIL_BACKEND='django.core.mail.backends.smtp.EmailBackend'
