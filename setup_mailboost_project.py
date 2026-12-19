import os
import sys
from pathlib import Path

# Project root
PROJECT_ROOT = Path(r'C:\Users\harshwardhan\Documents\emailauto\MailBoost_Project')

# Create mailboost project directory structure
mailboost_dir = PROJECT_ROOT / 'mailboost'
mailboost_dir.mkdir(parents=True, exist_ok=True)

# Create __init__.py
(mailboost_dir / '__init__.py').touch()

# Create settings.py
settings_content = '''"""
MailBoost - Email Marketing Automation Platform
Django Project Settings
"""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.1/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-mailboost-dev-key-change-in-production'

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
    # MailBoost Apps
    'accounts',
    'subscribers',
    'campaigns',
    'templates_manager',
    'automation',
    'analytics',
    'reports',
    'notifications',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'mailboost.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'mailboost.wsgi.application'

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Password validation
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
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# Static files
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

LOGIN_URL = '/accounts/login/'
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/'

# Email settings
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
EMAIL_HOST = 'smtp.example.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = ''
EMAIL_HOST_PASSWORD = ''
DEFAULT_FROM_EMAIL = 'noreply@mailboost.com'

# Session settings
SESSION_COOKIE_AGE = 86400
SESSION_SAVE_EVERY_REQUEST = True

# Security settings
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
'''
(mailboost_dir / 'settings.py').write_text(settings_content)

# Create urls.py
urls_content = '''"""
MailBoost URL Configuration
"""
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
]

# App URLs will be included here
'''
(mailboost_dir / 'urls.py').write_text(urls_content)

# Create wsgi.py
wsgi_content = '''"""
WSGI config for mailboost project.
"""
import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mailboost.settings')

application = get_wsgi_application()
'''
(mailboost_dir / 'wsgi.py').write_text(wsgi_content)

# Create asgi.py
asgi_content = '''"""
ASGI config for mailboost project.
"""
import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mailboost.settings')

application = get_asgi_application()
'''
(mailboost_dir / 'asgi.py').write_text(asgi_content)

# Create the apps directories
apps = ['accounts', 'subscribers', 'campaigns', 'templates_manager', 'automation', 'analytics', 'reports', 'notifications']
for app in apps:
    app_dir = mailboost_dir.parent / app
    app_dir.mkdir(parents=True, exist_ok=True)
    (app_dir / '__init__.py').touch()
    (app_dir / 'apps.py').touch()
    (app_dir / 'migrations').mkdir(parents=True, exist_ok=True)
    (app_dir / 'migrations' / '__init__.py').touch()
    (app_dir / 'templates').mkdir(parents=True, exist_ok=True)
    (app_dir / 'templates' / app).mkdir(parents=True, exist_ok=True)
    print(f"Created {app} app structure")

# Create templates directory at project level
templates_dir = PROJECT_DIR / 'templates'
templates_dir.mkdir(parents=True, exist_ok=True)
(static_dir = PROJECT_ROOT.parent / 'static'); static_dir.mkdir(parents=True, exist_ok=True)
(media_dir = PROJECT_ROOT.parent / 'media'); media_dir.mkdir(parents=True, exist_ok=True)

print("MailBoost project structure created successfully!")