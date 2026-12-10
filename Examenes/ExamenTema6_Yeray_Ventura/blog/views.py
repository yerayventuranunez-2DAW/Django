from django.shortcuts import render, redirect,get_object_or_404
from django.db.models import Q
from .models import Promocion
from django.contrib import messages
from .forms import (
    PromocionEliminarForm,
    PromocionCrearForm,
    BusquedaAvanzadaPromocionForm
)

# Create your views here.
def index(request):
    return render(request, 'index.html')


def menu_actualizar(request):
    return render(request, 'menu_actualizar.html')



def promociones(request):
    promociones = Promocion.objects.all()
    return render(request,'lista_promociones.html', {'promociones': promociones})

def lista_eliminar_promociones(request):
    promociones = Promocion.objects.all()
    return render(request, 'lista_eliminar_promociones.html', {'promociones': promociones})

def eliminar_promociones(request, promocion_nombre):
    promocion = get_object_or_404(Promocion, pk=promocion_nombre)

    if request.method == 'POST':
        descripcion = str(promocion)
        promocion.delete()
        messages.success(request, f"Promocion eliminada correctamente: {descripcion}")
        return redirect('lista_eliminar_promociones')

    formulario = PromocionEliminarForm(instance=promocion)
    return render(request, 'eliminar_promociones.html', {
        'formulario': formulario,
        'promocion': promocion
    })

def crear_promocion(request):
    if request.method == 'POST':
        formulario = PromocionCrearForm(request.POST)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, "Promocion creada correctamente.")
            return redirect('index')
    else:
        formulario = PromocionCrearForm()

    return render(request, 'crear_promocion.html', {'formulario': formulario})

def buscar_promocion(request):
    if len(request.GET) > 0:
        formulario = BusquedaAvanzadaPromocionForm(request.GET)

        if formulario.is_valid():
            mensaje_busqueda = "Se ha buscado por los siguientes valores:\n"
            QS = Promocion.objects.select_related('veterinario').prefetch_related('animales')

            texto = formulario.cleaned_data.get('texto')
            apto = formulario.cleaned_data.get('apto')

            fecha_inicio = formulario.cleaned_data.get('fecha_inicio')
            fecha_fin = formulario.cleaned_data.get('fecha_fin')
            usuarios = formulario.cleaned_data.get('usuario')

            if texto:
                QS = QS.filter(Q(nombre__icontains=texto) | Q(descripcion__icontains=texto))
                mensaje_busqueda += f"Nombre o descripción que contenga: {texto}\n"

    

            if fecha_inicio is not None:
                QS = QS.filter(fecha_programada__gte=fecha_inicio)
                mensaje_busqueda += f"Fecha desde: {fecha_inicio.strftime('%d/%m/%Y')}\n"

            if fecha_fin is not None:
                QS = QS.filter(fecha_programada__lte=fecha_fin)
                mensaje_busqueda += f"Fecha hasta: {fecha_fin.strftime('%d/%m/%Y')}\n"

            if usuarios:
                QS = QS.filter(animales__in=usuarios).distinct()
                mensaje_busqueda += f"Animales seleccionados: {usuarios.count()}\n"

            intervenciones = QS.all()
            return render(request, 'resultado_busqueda_intervencion.html', {
                'intervenciones': intervenciones,
                'mensaje_busqueda': mensaje_busqueda
            })
    else:
        formulario = BusquedaAvanzadaPromocionForm(None)

    return render(request, 'buscar_intervencion.html', {'formulario': formulario})