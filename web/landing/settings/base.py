"""
Django settings for configuration project on Heroku. For more info, see:
https://github.com/heroku/heroku-django-template

For more information on this file, see
https://docs.djangoproject.com/en/1.9/topics/settings/

For the full list of settings and their values, see
https://docs.djangoproject.com/en/1.9/ref/settings/
"""

import os

# Build paths inside the project like this: os.path.join(BASE_DIR, ...)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/1.9/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.environ.get("DEBUG")=="True"
PRODUCTION = os.environ.get("PRODUCTION")=="True"

#Email configuracion login
AUTH_EMAIL_VERIFICATION = True
AUTH_USER_MODEL = "accounts.MyUser"


#PayPal Config
PAYPAL_TEST = os.environ.get("PAYPAL_TEST")=="True"
PAYPAL_WPP_USER = os.environ.get("PAYPAL_WPP_USER")
PAYPAL_WPP_PASSWORD = os.environ.get("PAYPAL_WPP_PASSWORD")
PAYPAL_WPP_SIGNATURE = os.environ.get("PAYPAL_WPP_SIGNATURE")

SITE_ID = 1

#Piwik
PIWIK_DOMAIN_PATH = 'piwik.codipay.co'
PIWIK_SITE_ID = '1'
ANALYTICAL_AUTO_IDENTIFY=True

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.sites',
    # Disable Django's own staticfiles handling in favour of WhiteNoise, for
    # greater consistency between gunicorn and `./manage.py runserver`. See:
    # http://whitenoise.evans.io/en/stable/django.html#using-whitenoise-in-development
    'whitenoise.runserver_nostatic',
    'django.contrib.staticfiles',
    #Aplicaciones propias
    'accounts',
    'home',
    'pay',
    'codeqr',
    #PayPal IPN
    'paypal.standard',
    'paypal.standard.ipn',
    'paypal.pro',
    #django-analytical
    'analytical',
    # Login social
    'social_django',
    # Amazon S3
    's3direct',
]


MIDDLEWARE_CLASSES = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.auth.middleware.SessionAuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

AUTHENTICATION_BACKENDS = (
    # Django
    'django.contrib.auth.backends.ModelBackend',

)

ROOT_URLCONF = 'landing.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(os.path.dirname(__file__), 'templates').replace('\\','/'),],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.template.context_processors.media',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                # Python Social Auth Context Processors
                'social_django.context_processors.backends',
                'social_django.context_processors.login_redirect',
            ],
            'debug': DEBUG,
        },
    },
]



WSGI_APPLICATION = 'landing.wsgi.application'


# Database
# https://docs.djangoproject.com/en/1.9/ref/settings/#databases


AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Internationalization
# https://docs.djangoproject.com/en/1.9/topics/i18n/

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_L10N = True
USE_TZ = True

# Honor the 'X-Forwarded-Proto' header for request.is_secure()
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# Allow all host headers
ALLOWED_HOSTS = ['*']

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/1.9/howto/static-files/

STATIC_ROOT = os.path.join(PROJECT_ROOT, 'staticfiles')
STATIC_URL = '/static/'

# Extra places for collectstatic to find static files.
STATICFILES_DIRS = [
    os.path.join(PROJECT_ROOT, 'static'),

]
MEDIA_URL = '/static/media/'
MEDIA_ROOT = os.path.join(PROJECT_ROOT, "static/media/")


# Simplified static file serving.
# https://warehouse.python.org/project/whitenoise/
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'


#Email configuration default
DEFAULT_EMAIL_FROM = os.environ.get('DEFAULT_EMAIL_FROM')
DEFAULT_EMAIL_BCC = ''
EMAIL_HOST = os.environ.get('EMAIL_HOST')
EMAIL_PORT = os.environ.get('EMAIL_PORT')
EMAIL_USE_TLS = os.environ.get('EMAIL_USE_TLS')=="True"
EMAIL_USE_SSL = os.environ.get('EMAIL_USE_SSL')=="True"
SERVER_EMAIL = os.environ.get('SERVER_EMAIL')
EMAIL_BACKEND='django.core.mail.backends.smtp.EmailBackend'

#Email default hola@codipay.co
EMAIL_HOST_USER = os.environ.get('EMAIL_HOST_USER')
EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_HOST_PASSWORD')

#Email samir.angulo@codipay.co
EMAIL_HOST_USER_SAMIR_ANGULO = os.environ.get('EMAIL_HOST_USER_SAMIR_ANGULO')
EMAIL_HOST_PASSWORD_SAMIR_ANGULO = os.environ.get('EMAIL_HOST_PASSWORD_SAMIR_ANGULO')

#Email ramiro.villada@codipay.co
EMAIL_HOST_USER_RAMIRO_VILLADA = os.environ.get('EMAIL_HOST_USER_RAMIRO_VILLADA')
EMAIL_HOST_PASSWORD_RAMIRO_VILLADA = os.environ.get('EMAIL_HOST_PASSWORD_RAMIRO_VILLADA')

#Email javier.vidal@codipay.co
EMAIL_HOST_USER_JAVIER_VIDAL = os.environ.get('EMAIL_HOST_USER_JAVIER_VIDAL')
EMAIL_HOST_PASSWORD_JAVIER_VIDAL = os.environ.get('EMAIL_HOST_PASSWORD_JAVIER_VIDAL')

#Email gaston.zarate@codipay.co
EMAIL_HOST_USER_GASTON_ZARATE = os.environ.get('EMAIL_HOST_USER_GASTON_ZARATE')
EMAIL_HOST_PASSWORD_GASTON_ZARATE = os.environ.get('EMAIL_HOST_PASSWORD_GASTON_ZARATE')

#Email soporte@codipay.co
EMAIL_HOST_USER_SOPORTE = os.environ.get('EMAIL_HOST_USER_SOPORTE')
EMAIL_HOST_PASSWORD_SOPORTE = os.environ.get('EMAIL_HOST_PASSWORD_SOPORTE')

#Email finanzas@codipay.co
EMAIL_HOST_USER_FINANZAS = os.environ.get('EMAIL_HOST_USER_FINANZAS')
EMAIL_HOST_PASSWORD_FINANZAS = os.environ.get('EMAIL_HOST_PASSWORD_FINANZAS')

#Email finanzas@codipay.co
EMAIL_HOST_USER_FELICIDAD= os.environ.get('EMAIL_HOST_USER_FELICIDAD')
EMAIL_HOST_PASSWORD_FELICIDAD = os.environ.get('EMAIL_HOST_PASSWORD_FELICIDAD')

