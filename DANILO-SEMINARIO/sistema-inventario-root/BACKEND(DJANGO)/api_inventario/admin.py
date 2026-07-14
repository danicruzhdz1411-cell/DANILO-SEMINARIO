from django.contrib import admin
from .models import (
    Producto, 
    Categoria,
    Personal,
    Administrador,
    Asistencia,
    Entradaysalidadelproducto,
    Registro
)

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'descripcion')


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'cantidad', 'caducidad', 'precio')


@admin.register(Personal)
class PersonalAdmin(admin.ModelAdmin):
    list_display = ('numerodecontrol', 'nombre', 'puesto', 'añosdetrabajo')


@admin.register(Administrador)
class AdministradorAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre')


@admin.register(Asistencia)
class AsistenciaAdmin(admin.ModelAdmin):
    list_display = ('id_asistencia', 'fecha', 'hora', 'estado')


@admin.register(Entradaysalidadelproducto)
class EntradaysalidadelproductoAdmin(admin.ModelAdmin):
    list_display = (
        'id_salida',
        'fecha',
        'cantidad',
        'motivo',
        'id_entrtada',
        'numerodefactura'
    )
