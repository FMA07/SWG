from django.contrib import admin
from .models import Categoria, Subcategoria, Edicion
import json
# Register your models here.

class EdicionAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion', 'creado_por', 'fecha_creacion', 'coordenadas')

    def coordenadas(self, obj):
        return json.dumps(obj.coordenadas, ensure_ascii=False)[:100] + "..."
    coordenadas.short_description = 'Coordenadas'

admin.site.register(Categoria)
admin.site.register(Subcategoria)
admin.site.register(Edicion)