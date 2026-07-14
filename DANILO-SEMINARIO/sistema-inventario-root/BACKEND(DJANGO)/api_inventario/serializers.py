from rest_framework import serializers
from .models import Producto, Categoria, Personal, Administrador, Asistencia, Entradaysalidadelproducto

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'

class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = '__all__'

class PersonalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Personal
        fields = '__all__'

class AdministradorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Administrador
        fields = '__all__'

class AsistenciaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Asistencia
        fields = '__all__'

class EntradaysalidadelproductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Entradaysalidadelproducto
        fields = '__all__'

