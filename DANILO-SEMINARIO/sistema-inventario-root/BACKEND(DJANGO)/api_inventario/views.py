from django.http import JsonResponse
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.shortcuts import redirect
from .models import Categoria,Producto,Personal,Administrador, Asistencia,Entradaysalidadelproducto

def CategoriaAdmin(request):
    categorias = Categoria.odjects.all().values('id','nombre','descripcion')
    return JsonResponse(list(categorias),safe=False, json_dumps_params={'ensure_ascii':False})

    def ProductoAdmin(request):
    productos = Producto.odjects.all().values(
    'codigo',
    'nombre',
    'cantidad',
    'caducidad',
    'precio')
    return JsonResponse(list(productos),safe=False, json_dumps_params={'ensure_ascii':False})

    def PersonalAdmin(request):
    personal = Personal.odjects.all().values(
        'numerodecontrol',
        'nombre',
        'puesto',
        'añosdetrabajo')
    return JsonResponse(list(personal),safe=False, json_dumps_params={'ensure_ascii':False})

    def AdministradorAdmin(request):
    administrador = Administrador.odjects.all().values('id','nombre')
    return JsonResponse(list(administrador),safe=False, json_dumps_params={'ensure_ascii':False})

    def AsistenciaAdmin(request):
    asistencia = Asistencia.odjects.all().values(
        'id_asistencia',
        'fecha',
        'hora',
        'estado')
    return JsonResponse(list(asistencia),safe=False, json_dumps_params={'ensure_ascii':False})

    def EntradaysalidadelproductoAdmin(request):
    entradaysalidadelproducto = Entradaysalidadelproducto.odjects.all().values(
    'id_salida',
    'fecha',
    'cantidad',
    'motivo',
    'id_entrtada',
    'fecha',
    'cantidad',
    'numerodefactura')
    return JsonResponse(list(entradaysalidadelproducto),safe=False, json_dumps_params={'ensure_ascii':False})
   
    def autologin(request)
    try:
        user = User.odjects.get(username ='Danilo')
        login(request, user, backend'django.contrib.auth.backends.ModelBackends')
        return redirect('/admin/')
        except user DoesNotExist:
            return JsonResponse('error':("El usuario no existe en la base de datos"),status=404)