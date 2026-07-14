import os
 from django.core.wsgi import get_wsgi_application
 os.environ.setdefault('__SETTINGS_MODULE','inventario_project.settings')
 os.environ.setdefault('DJANGO___SETTINGS_MODULE','inventario_project.settings')
 application = get_wsgi_application()