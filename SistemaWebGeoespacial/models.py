from django.db import models
from django.conf import settings

# Create your models here.  

#Pienso que se puede tener una tabla de Edicion, la categoría correspondería a otra tabla basada en las categorias de la página del Sig
#a su vez, cada categoría tendría relación con otra tabla de subcategorías
class Categoria(models.Model):
    Nombre = models.CharField(max_length=100) #Ejemplo, Ambiental, Servicios, Seguridad, Vialidad, etc

class Subcategoria(models.Model):
    categoria           = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    nombre              = models.CharField(max_length=100) #Ejemplo, para Ambiental: microbasurales, focos de incendio, etc
    
class Edicion(models.Model):
    nombre              = models.CharField(max_length=100)
    descripcion         = models.TextField()
    cambio_realizado    = models.CharField(max_length=200)
    creado_por          = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    fecha_creacion      = models.DateTimeField(auto_now_add=True)
    categoria           = models.ForeignKey(Categoria, on_delete=models.CASCADE)  
    subcategoria        = models.ForeignKey(Subcategoria, on_delete=models.CASCADE)
    coordenadas         = models.JSONField()


    