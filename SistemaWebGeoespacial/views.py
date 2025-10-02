from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import RegistroForm, InfoTablaForm

# Create your views here.

# Vistas para las páginas principales
def mapa(request):
    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('login')
        form = InfoTablaForm(request.POST)
        if form.is_valid():
            nombre = form.cleaned_data['nombre']
            descripcion = form.cleaned_data['descripcion']
            clase = form.cleaned_data['clase']
            subclase = form.cleaned_data['subclase']
            return redirect('mapa') 
    return render(request, 'mapa.html', {'form': InfoTablaForm()})
def pagregistro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('mapa')
    else:
        form = RegistroForm()
    return render(request, 'registro.html', {'form': form})
def paglogin(request):
    return render(request, 'login.html')