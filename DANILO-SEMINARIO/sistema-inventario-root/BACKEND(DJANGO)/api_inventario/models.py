from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    codigo = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=150)
    cantidad = models.IntegerField()
    caducidad = models.TextField(blank=True, null=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.nombre} ({self.codigo})"


class Personal(models.Model):
    numerodecontrol = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=150)
    puesto = models.TextField(blank=True, null=True)
    añosdetrabajo = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} ({self.numerodecontrol})"


class Administrador(models.Model):
    identificador = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=150)

    def __str__(self):
        return f"{self.identificador} ({self.nombre})"


class Asistencia(models.Model):
    id_asistencia = models.CharField(max_length=50, unique=True)
    fecha = models.CharField(max_length=150)
    hora = models.TextField(blank=True, null=True)
    estado = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.id_asistencia} ({self.estado})"


class EntradaYSalidaDelProducto(models.Model):
    id_salida = models.CharField(max_length=50, unique=True)
    fecha = models.CharField(max_length=150)
    cantidad = models.IntegerField()
    motivo = models.TextField(blank=True, null=True)
    id_entrada = models.DecimalField(max_digits=10, decimal_places=2)
    numerodefactura = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.id_salida} ({self.id_entrada})"
