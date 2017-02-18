from .base import *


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


# Allow all host headers
ALLOWED_HOSTS = ['*']

#Piwik
PIWIK_DOMAIN_PATH = 'piwik.codipay.co'
PIWIK_SITE_ID = '1'
ANALYTICAL_AUTO_IDENTIFY=True


# Extra places for collectstatic to find static files.
STATICFILES_DIRS = [
    os.path.join(PROJECT_ROOT, 'static'),
]

INSTALLED_APPS += [
    #Debug
    'django_extensions',
    #Celery
    'djcelery',
    # Disable Django's own staticfiles handling in favour of WhiteNoise, for
    # greater consistency between gunicorn and `./manage.py runserver`. See:
    # http://whitenoise.evans.io/en/stable/django.html#using-whitenoise-in-development
    'whitenoise.runserver_nostatic',
    'django.contrib.staticfiles',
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
    # LinkedIn
    'social_core.backends.linkedin.LinkedinOAuth2',

    # Django
    'django.contrib.auth.backends.ModelBackend',

)


EMAIL_HOST_USER_DEBUG = os.environ.get('EMAIL_HOST_USER_DEBUG')
EMAIL_HOST_PASSWORD_DEBUG = os.environ.get('EMAIL_HOST_PASSWORD_DEBUG')

MEDIA_URL = '/static/media/'
MEDIA_ROOT = os.path.join(PROJECT_ROOT, "static/media/")

