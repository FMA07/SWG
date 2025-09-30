from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import RegistroForm

# Create your views here.

# Vistas para las páginas principales
def mapa(request):
    return render(request, 'mapa.html')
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