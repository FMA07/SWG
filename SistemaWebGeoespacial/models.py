from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError

# Create your models here.  

#Pienso que se puede tener una tabla de Edicion, la categoría correspondería a otra tabla basada en las categorias de la página del Sig
#a su vez, cada categoría tendría relación con otra tabla de subcategorías
class Categoria(models.Model):
    nombre = models.CharField(max_length=100) #Ejemplo, Ambiental, Servicios, Seguridad, Vialidad, etc

    def __str__(self):
        return self.nombre

class Subcategoria(models.Model):
    categoria           = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    nombre              = models.CharField(max_length=100) #Ejemplo, para Ambiental: microbasurales, focos de incendio, etc

    def __str__(self):
        return f'Nombre: {self.nombre}'
    
class Edicion(models.Model):
    nombre              = models.CharField(max_length=100)
    descripcion         = models.TextField()
    cambio_realizado    = models.CharField(max_length=200)
    creado_por          = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    fecha_creacion      = models.DateTimeField(auto_now_add=True)
    categoria           = models.ForeignKey(Categoria, on_delete=models.CASCADE)  
    subcategoria        = models.ForeignKey(Subcategoria, on_delete=models.CASCADE)
    coordenadas         = models.JSONField()

    def clean(self):
        if not isinstance(self.coordenadas, dict) or 'type' not in self.coordenadas:
            raise ValidationError('El campo coordenadas debe tener un objeto GeoJSON válido.')

    def __str__(self):
        return f'Nombre: {self.nombre}, Descripción: {self.descripcion}. Autor: {self.creado_por.username}. Coordenadas: {self.coordenadas}, FechaCreación: {self.fecha_creacion}'