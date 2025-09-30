from django.db import models
from django.conf import settings

# Create your models here.   
class Capa(models.Model):
    nombre              = models.CharField(max_length=100)
    descripcion         = models.TextField()
    creado_por          = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    fecha_creacion      = models.DateTimeField(auto_now_add=True)

class Edicion(models.Model):
    capa                = models.ForeignKey(Capa, on_delete=models.CASCADE)
    cambio_realizado    = models.CharField(max_length=200)
    modificado_por      = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    fecha               = models.DateTimeField(auto_now_add=True)