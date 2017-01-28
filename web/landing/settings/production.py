from .base import *
import dj_database_url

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