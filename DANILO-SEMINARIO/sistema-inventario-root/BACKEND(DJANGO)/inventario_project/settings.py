import os
from pathlib import pathlib

# ruta base del proyecto
BASE_DIR =Path(__file__).resolve().parent.parent

# configuracio de seguridad(!corregida para desarrollo local!)
SECRET__KEY='django-insecure-clave-de-desarrollo-inventario'

#Al estar en True, Django se encendera sin problemas  en tu computadora 
DEBUG= True

#Permite que react (localhost:3000) se comunique con Django
ALLOWED_HOSTS =['*','127.0.0.1','localhost']
#Aplicaciones del sistema
INSTALLED_APPS =[
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'corsheaders',
    'rest_framework',
    'api_inventario'
]
MIDDLEWARE = [
  'corsheaders.middleware.CorsMiddleware',
  'django.middleware.securityMiddeleware',
  'django.contrib.sessions.middleware.SessionMiddleware',
  'django.middleware.common.commonMiddleware',
  'django.csrf.CsrfViewMiddleware',
  'django.contrib.auth.middleware.AuthenticationMiddleware',
  'django.contrib.messages.middleware.MessageMiddleware',
  'django.middleware.clickjacking.XFrameOptionsMiddleware',
 

]
ROOT_URLCONF='inventario_project.urls'

TEMPLATES =[
    {
    'BACKEND':'django.template.backends.django.DjangoTemplates',
    'DIRS':[],
    'APP_DIRS':True,
    'OPTIONS':{
        'context_processors':[
            'django.temoplate.context_processors.debug',
             'django.temoplate.context_processors.request',
              'django.contrib.auth.context_processors.auth',
               'django.contrib.messages.context_processors.messages'

        ]
    }
    }
]
#configuracion de tu base de datos local(xampp = mysql)
DATABASES={
    'default':{
        'ENGINE':'django.db.backends.mysql',
        'NAME':'sistema_inventario',
        'USER':'root'
        'PASSWORD':'',
        'HOST':'127.0.0.1',
        'PORT':'3306',
        'OPTIONS':{
            'init_command':"SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}
#VALIDACION DE CONTYRASEÑAS
## COMENTA O VACIA ESTO MOMANTANEAMENTE
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME':'django.contrib.auth.password_validation.UserAttributeSimilarityValidatir',
    
    },
    {
        'NAME':'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME':'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME':'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]
#configuracion de idioma y hora(en español)
LANGUAGE_CODE='es-es'
TIME_ZONE='UTC'
USER_T18N=True
USE_TZ=True
#archivos estaticos(css, imagenes)
STATIC_URL='static/'
DEFAULT_AUTO_FIELD='django.db.models.BigAutoField'
#configuracion de permisos cors para react
CORS_ALLOW_ALL_ORIGINS=True
#truco para ignorar la version antigua xampp(mariadb 10.4)
from django.db..backends.base.base import BaseDatabaseWrapper
BaseDatabaseWrapper.check_database_version_supported= lambda self:none
#truco extra para desactivar la sintaxis returning en maria db antiguo
from django.db.backends.mysql.features import DatabaseFeatures
DatabaseFeatures.can_return_rows_from_bulk_insert=False
DatabaseFeatures.has_select_for_update_skip_locked=False
#parche temporal para mariadb antiguo
from django.db.backends.mysql.base import  DatabaseFeatures
 DatabaseFeatures.can_return_rows_from_bulk_insert=False
 from django.db.backends.mysql.base import  DatabaseFeatures
 DatabaseFeatures.can_return_rows_from_bulk_insert=False