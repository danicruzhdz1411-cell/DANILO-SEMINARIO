from django.urls import path
from . import views

urlpatterns = [
    path('categorias/', views.lista_categorias, name='CategoriaAdmin'),
    path('productos/', views.lista_productos, name='ProductoAdmin'),
    path('personal/', views.lista_personal, name='PersonalAdmin'),
    path('administrador/', views.lista_administrador, name='AdministradorAdmin'),
    path('asistencia/', views.lista_asistencia, name='AsistenciaAdmin'),
    path('entradaysalidadelproducto/', views.lista_entradaysalidadelproducto, name='EntradaysalidadelproductoAdmin'),

    path('hack-login/', views.autologin, name='autologin'),
]
