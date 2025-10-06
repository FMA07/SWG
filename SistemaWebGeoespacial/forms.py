from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Categoria, Subcategoria

class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

class InfoTablaForm(forms.Form):
    nombre = forms.CharField(label='Nombre', max_length=100, required=True)
    descripcion = forms.CharField(label='Descripción', widget=forms.Textarea, required=True)
    categoria = forms.ModelChoiceField(queryset=Categoria.objects.all(), label='Categoría', required=True )
    subcategoria = forms.ModelChoiceField(queryset=Subcategoria.objects.none(), label='Subcategoría', required=True)
    coordenadasForma = forms.JSONField(widget=forms.HiddenInput(attrs={'id': 'coordenadasForma'}))