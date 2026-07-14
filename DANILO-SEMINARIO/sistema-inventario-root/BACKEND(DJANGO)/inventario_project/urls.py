from django.contrib import admin
from django.urls import path, include

#!ojo! Asegurate de que todo este en minusculas
urlpatterns=[
    path('admin/', admin.site.urls),
    path('api/',include('api_inventario.urls')),
]