from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

from dotenv import load_dotenv
import os

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
DEBUG = True

ALLOWED_HOSTS = []
STATIC_URL = '/static/'
INSTALLED_APPS = [
    'django.contrib.contenttypes',
    'django.contrib.auth',
    'rest_framework',
    'django.contrib.staticfiles', 

    'users',
    'permissions',
]

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [],
        },
    },
]
MIDDLEWARE = [
    'django.middleware.common.CommonMiddleware',
    'auth_system.middleware.JWTAuthMiddleware',
]

ROOT_URLCONF = 'auth_system.urls'

WSGI_APPLICATION = 'auth_system.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',  # 👈 проще для старта
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'