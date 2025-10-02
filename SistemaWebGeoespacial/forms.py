from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

class InfoTablaForm(forms.Form):
    nombre = forms.CharField(label='Nombre', max_length=100, required=True)
    descripcion = forms.CharField(label='Descripción', widget=forms.Textarea, required=True)
    #Podría hacerse que tanto las categorias como las subcategorías se obtengan de la base de datos. Por mientras son fijas
    opciones_categoria = [
        ('opcion1', 'Ambiental'), #Pensado para microbasurales, focos de incendio, etc
        ('opcion2', 'Servicios'), #Pensado para servicios como los de la página del mapa digital SIG
        ('opcion3', 'Seguridad'), #Pensado para robos, asaltos, accidentes de tráfico, etc
        ('opcion4', 'Vialidad')   #Pensado para avisar de caminos en mal estado (agregar otras opciones después)
    ]
    categoria = forms.ChoiceField(label='Categoría', choices=opciones_categoria, required=True)
    subcategoria = forms.ChoiceField(label='Subcategoría', choices=[], required=True)
    coordenadasForma = forms.JSONField(widget=forms.HiddenInput())