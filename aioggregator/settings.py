from pathlib import Path

from pydantic_settings import BaseSettings
from django.utils.translation import gettext_lazy as _


class Settings(BaseSettings):
    postgres_db: str
    postgres_user: str
    postgres_password: str
    postgres_host: str
    postgres_port: int
    redis_host: str
    redis_port: int
    tg_bot_token: str
    tg_chat_id: str
    debug: bool
    class Config:
        env_file = ".env"

env_settings = Settings()  # pyright: ignore[reportCallIssue]

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-pzj5q^83o6fw)7k(2oh2g8w3)ad*__3nux3l3@tt&omc&@4v*s'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = []

# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.postgres',
    'blog',
    'taggit',
    'rosetta',
    'parler',
    'main'
]
if env_settings.debug:
    INSTALLED_APPS.append('debug_toolbar')

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.locale.LocaleMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
if env_settings.debug:
    MIDDLEWARE.insert(0, 'debug_toolbar.middleware.DebugToolbarMiddleware')

ROOT_URLCONF = 'aioggregator.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'aioggregator.wsgi.application'

CACHES = {
	'default': {
		'BACKEND': 'django.core.cache.backends.redis.RedisCache',
		'LOCATION': f'redis://{env_settings.redis_host}:{env_settings.redis_port}',
        'TIMEOUT': 300
	}
}

# Database
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': env_settings.postgres_db,
        'USER': env_settings.postgres_user,
        'PASSWORD': env_settings.postgres_password,
        'HOST': env_settings.postgres_host,
        'PORT': env_settings.postgres_port
    }
}


# Password validation
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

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
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGES = [
	('en', _('English')),
	('ru', _('Russian')),
]

PARLER_LANGUAGES = {
	None: (
		{'code': 'en'},
		{'code': 'ru'},
	),
	'default': {
		'fallback': 'en',
		'hide_untranslated': False,
	}
}

LANGUAGE_CODE = 'en'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True

LOCALE_PATHS = [
    BASE_DIR / 'locale',
]

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = 'static/'

# Default primary key field type
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

REDIS_PORT = env_settings.redis_port
REDIS_HOST = env_settings.redis_host
ENV_DEBUG = env_settings.debug

TG_BOT_TOKEN = env_settings.tg_bot_token
TG_CHAT_ID = env_settings.tg_chat_id

INTERNAL_IPS = [
	'127.0.0.1',
    'localhost'
]

if env_settings.debug:
	import mimetypes
	
	mimetypes.add_type('application/javascript', '.js', True)
	mimetypes.add_type('text/css', '.css', True)