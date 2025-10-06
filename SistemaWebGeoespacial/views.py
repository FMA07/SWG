from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.http import JsonResponse
from django.core.serializers.json import DjangoJSONEncoder
from .forms import RegistroForm, InfoTablaForm
from .models import Edicion, Subcategoria
import json

# Create your views here.

# Vistas para las páginas principales

def mapa(request):
    if request.method == 'POST':
        pass
        if not request.user.is_authenticated:
            return redirect('login')

        form = InfoTablaForm(request.POST)
        #Esta primera parte es para actualizar las subcategorías según la categoría seleccionada
        categoria_id = request.POST.get('categoria')
        if categoria_id:
            form.fields['subcategoria'].queryset = Subcategoria.objects.filter(categoria_id=categoria_id)
        else:
            form.fields['subcategoria'].queryset = Subcategoria.objects.none()
        #Esta otra parte valida y guarda la información del formulario
        if form.is_valid():
            nombre = form.cleaned_data['nombre']
            descripcion = form.cleaned_data['descripcion']
            categoria = form.cleaned_data['categoria']       
            subcategoria = form.cleaned_data['subcategoria'] 
            coordenadas = request.POST.get('coordenadasForma')
            Edicion.objects.create(
                nombre=nombre,
                descripcion=descripcion,
                cambio_realizado="Creación de nueva edición",
                creado_por=request.user,
                categoria=categoria,
                subcategoria=subcategoria,
                coordenadas=json.loads(coordenadas)
            )
            return redirect('mapa')
        else:
            print("Errores en el formulario:", form.errors)
    else:
        form = InfoTablaForm()

    #Estas próximas líneas permiten mostrar en el mapa solo las ediciones de las personas que tienen el grado de staff
    ediciones_staff = Edicion.objects.filter(creado_por__is_staff=True)
    ediciones_data = [{
        "nombre": e.nombre,
        "descripcion": e.descripcion,
        "coordenadas": e.coordenadas,
    }
    for e in ediciones_staff
    ]
    print(json.dumps(ediciones_data, indent=2))

    return render(request, 'mapa.html', {'form': form, 'ediciones': json.dumps(ediciones_data, cls=DjangoJSONEncoder)})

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

# Vista para que aparezcan las subcategorías según la categoría seleccionada
def get_subcategorias(request, categoria_id):
    subcategorias = Subcategoria.objects.filter(categoria_id=categoria_id).values("id", "nombre")
    return JsonResponse(list(subcategorias), safe=False)