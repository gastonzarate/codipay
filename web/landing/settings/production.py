from .base import *
import dj_database_url

#Facebook Keys
SOCIAL_AUTH_FACEBOOK_KEY = os.environ.get('SOCIAL_AUTH_FACEBOOK_KEY')
SOCIAL_AUTH_FACEBOOK_SECRET = os.environ.get('SOCIAL_AUTH_FACEBOOK_SECRET')
SOCIAL_AUTH_FACEBOOK_SCOPE = ['email']
SOCIAL_AUTH_FACEBOOK_PROFILE_EXTRA_PARAMS = {
  'fields': 'id, name, email'
}

SOCIAL_AUTH_PROTECTED_USER_FIELDS = ['email',]
SOCIAL_AUTH_USER_MODEL = 'accounts.MyUser'
SOCIAL_AUTH_ASSOCIATE_BY_MAIL = True

#Twitter keys
SOCIAL_AUTH_TWITTER_KEY = os.environ.get('SOCIAL_AUTH_TWITTER_KEY')
SOCIAL_AUTH_TWITTER_SECRET = os.environ.get('SOCIAL_AUTH_TWITTER_SECRET')

#Google keys
SOCIAL_AUTH_GOOGLE_OAUTH2_KEY = os.environ.get('SOCIAL_AUTH_GOOGLE_OAUTH2_KEY')
SOCIAL_AUTH_GOOGLE_OAUTH2_SECRET = os.environ.get('SOCIAL_AUTH_GOOGLE_OAUTH2_SECRET')

#Redirect login
SOCIAL_AUTH_LOGIN_REDIRECT_URL = "/codeqr/commerce"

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


ALLOWED_HOSTS = ['www.codipay.co','codipay.co']


DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
    }
}


# Update database configuration with $DATABASE_URL.
db_from_env = dj_database_url.config(conn_max_age=500)
DATABASES['default'].update(db_from_env)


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

