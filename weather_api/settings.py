"""
Django settings for weather_api project.
Generado por 'django-admin startproject' usando Django 5.2.7.
"""

from pathlib import Path

# ----------------------------------------------------------
# BASE DIR
# ----------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

# ----------------------------------------------------------
# CONFIGURACIÓN BÁSICA
# ----------------------------------------------------------
SECRET_KEY = 'django-insecure-&e*o_aviz@o%r8f83b(y-0#b$g+js4um49y#_7*y-0r*&z&4*6'
DEBUG = True
ALLOWED_HOSTS = []

# ----------------------------------------------------------
# APLICACIONES INSTALADAS
# ----------------------------------------------------------
INSTALLED_APPS = [
    # Django apps principales
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Terceros
    'rest_framework',              
    'rest_framework.authtoken',    
    'drf_yasg',                    #  Swagger UI para documentación

    # Aplicaciones locales
    'temperatures',           
]

# ----------------------------------------------------------
# MIDDLEWARE
# ----------------------------------------------------------
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# ----------------------------------------------------------
# URLS / WSGI
# ----------------------------------------------------------
ROOT_URLCONF = 'weather_api.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],  # puedes agregar rutas personalizadas si tienes plantillas
        'APP_DIRS': True,  #  necesario para que Swagger encuentre sus templates
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',  # requerido por drf-yasg
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'weather_api.wsgi.application'

# ----------------------------------------------------------
# BASE DE DATOS
# ----------------------------------------------------------
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# ----------------------------------------------------------
# VALIDADORES DE CONTRASEÑA
# ----------------------------------------------------------
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# ----------------------------------------------------------
# INTERNACIONALIZACIÓN
# ----------------------------------------------------------
LANGUAGE_CODE = 'es-es'
TIME_ZONE = 'Europe/Madrid'   #  ajustado para España
USE_I18N = True
USE_TZ = True

# ----------------------------------------------------------
# ARCHIVOS ESTÁTICOS
# ----------------------------------------------------------
STATIC_URL = 'static/'
STATICFILES_DIRS = []  # puedes dejar vacío o agregar rutas de assets locales

# ----------------------------------------------------------
# CONFIGURACIÓN REST FRAMEWORK
# ----------------------------------------------------------
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ]
}

# ----------------------------------------------------------
# CLAVE PRIMARIA POR DEFECTO
# ----------------------------------------------------------
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
