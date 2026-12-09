from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib import messages
from .models import Intervencion, Comentario
from .forms import (
    IntervencionCrearForm,
    IntervencionActualizarForm,
    IntervencionEliminarForm,
    BusquedaAvanzadaIntervencionForm,
    ComentarioCrearForm,
    ComentarioActualizarForm,
    ComentarioEliminarForm,
    BusquedaAvanzadaComentarioForm,
)

def index(request):
    return render(request, 'index.html')

# ==========================================
# VISTAS DE LOS 4 MENÚS DEL NAV
# ==========================================
def menu_crear(request):
    return render(request, 'menu_crear.html')

def menu_eliminar(request):
    return render(request, 'menu_eliminar.html')

def menu_actualizar(request):
    return render(request, 'menu_actualizar.html')

def menu_leer(request):
    return render(request, 'menu_leer.html')


# ==========================================
# MODELO 1: INTERVENCIÓN (CRUD COMPLETO)
# ==========================================

# 1. CREAR
def crear_intervencion(request):
    if request.method == 'POST':
        formulario = IntervencionCrearForm(request.POST)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, "Intervención creada correctamente.")
            return redirect('index')
    else:
        formulario = IntervencionCrearForm()

    return render(request, 'crear_intervencion.html', {'formulario': formulario})


# 2. ELIMINAR
def lista_eliminar_intervencion(request):
    intervenciones = Intervencion.objects.all()
    return render(request, 'lista_eliminar_intervencion.html', {'intervenciones': intervenciones})

def eliminar_intervencion(request, intervencion_id):
    intervencion = get_object_or_404(Intervencion, pk=intervencion_id)

    if request.method == 'POST':
        descripcion = str(intervencion)
        intervencion.delete()
        messages.success(request, f"Intervención eliminada correctamente: {descripcion}")
        return redirect('lista_eliminar_intervencion')

    formulario = IntervencionEliminarForm(instance=intervencion)
    return render(request, 'eliminar_intervencion.html', {
        'formulario': formulario,
        'intervencion': intervencion
    })


# 3. ACTUALIZAR
def lista_actualizar_intervencion(request):
    intervenciones = Intervencion.objects.all()
    return render(request, 'lista_actualizar_intervencion.html', {'intervenciones': intervenciones})

def actualizar_intervencion(request, intervencion_id):
    intervencion = get_object_or_404(Intervencion, pk=intervencion_id)

    if request.method == 'POST':
        formulario = IntervencionActualizarForm(request.POST, instance=intervencion)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, "Intervención actualizada correctamente.")
            return redirect('lista_actualizar_intervencion')
    else:
        formulario = IntervencionActualizarForm(instance=intervencion)

    return render(request, 'actualizar_intervencion.html', {
        'formulario': formulario,
        'intervencion': intervencion
    })


# 4. LEER (BÚSQUEDA AVANZADA)
def buscar_intervencion(request):
    if len(request.GET) > 0:
        formulario = BusquedaAvanzadaIntervencionForm(request.GET)

        if formulario.is_valid():
            mensaje_busqueda = "Se ha buscado por los siguientes valores:\n"
            QS = Intervencion.objects.select_related('veterinario').prefetch_related('animales')

            texto = formulario.cleaned_data.get('texto')
            apto = formulario.cleaned_data.get('apto')
            riesgo_min = formulario.cleaned_data.get('riesgo_min')
            riesgo_max = formulario.cleaned_data.get('riesgo_max')
            fecha_desde = formulario.cleaned_data.get('fecha_desde')
            fecha_hasta = formulario.cleaned_data.get('fecha_hasta')
            animales = formulario.cleaned_data.get('animales')
            no_completadas = formulario.cleaned_data.get('no_completadas')

            if texto:
                QS = QS.filter(Q(nombre__icontains=texto) | Q(descripcion__icontains=texto))
                mensaje_busqueda += f"Nombre o descripción que contenga: {texto}\n"

            if apto:
                queryOR = Q(apto=apto[0])
                for estado in apto[1:]:
                    queryOR |= Q(apto=estado)
                QS = QS.filter(queryOR)
                mensaje_busqueda += f"Estado apto: {', '.join(apto)}\n"

            if riesgo_min is not None:
                QS = QS.filter(nivel_riesgo__gte=riesgo_min)
                mensaje_busqueda += f"Riesgo mínimo: {riesgo_min}\n"

            if riesgo_max is not None:
                QS = QS.filter(nivel_riesgo__lte=riesgo_max)
                mensaje_busqueda += f"Riesgo máximo: {riesgo_max}\n"

            if fecha_desde is not None:
                QS = QS.filter(fecha_programada__gte=fecha_desde)
                mensaje_busqueda += f"Fecha desde: {fecha_desde.strftime('%d/%m/%Y')}\n"

            if fecha_hasta is not None:
                QS = QS.filter(fecha_programada__lte=fecha_hasta)
                mensaje_busqueda += f"Fecha hasta: {fecha_hasta.strftime('%d/%m/%Y')}\n"

            if animales:
                QS = QS.filter(animales__in=animales).distinct()
                mensaje_busqueda += f"Animales seleccionados: {animales.count()}\n"

            if no_completadas:
                QS = QS.filter(completada=False)
                mensaje_busqueda += "Solo intervenciones no completadas\n"

            intervenciones = QS.all()
            return render(request, 'resultado_busqueda_intervencion.html', {
                'intervenciones': intervenciones,
                'mensaje_busqueda': mensaje_busqueda
            })
    else:
        formulario = BusquedaAvanzadaIntervencionForm(None)

    return render(request, 'buscar_intervencion.html', {'formulario': formulario})


# ==========================================
# MODELO 2: COMENTARIO (CRUD COMPLETO)
# ==========================================

# 1. CREAR
def crear_comentario(request):
    if request.method == 'POST':
        formulario = ComentarioCrearForm(request.POST)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, "Comentario creado correctamente.")
            return redirect('index')
    else:
        formulario = ComentarioCrearForm()

    return render(request, 'crear_comentario.html', {'formulario': formulario})


# 2. ELIMINAR
def lista_eliminar_comentario(request):
    comentarios = Comentario.objects.all()
    return render(request, 'lista_eliminar_comentario.html', {'comentarios': comentarios})

def eliminar_comentario(request, comentario_id):
    comentario = get_object_or_404(Comentario, pk=comentario_id)

    if request.method == 'POST':
        descripcion = str(comentario)
        comentario.delete()
        messages.success(request, f"Comentario eliminado correctamente: {descripcion}")
        return redirect('lista_eliminar_comentario')

    formulario = ComentarioEliminarForm(instance=comentario)
    return render(request, 'eliminar_comentario.html', {
        'formulario': formulario,
        'comentario': comentario
    })


# 3. ACTUALIZAR
def lista_actualizar_comentario(request):
    comentarios = Comentario.objects.all()
    return render(request, 'lista_actualizar_comentario.html', {'comentarios': comentarios})

def actualizar_comentario(request, comentario_id):
    comentario = get_object_or_404(Comentario, pk=comentario_id)

    if request.method == 'POST':
        formulario = ComentarioActualizarForm(request.POST, instance=comentario)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, "Comentario actualizado correctamente.")
            return redirect('lista_actualizar_comentario')
    else:
        formulario = ComentarioActualizarForm(instance=comentario)

    return render(request, 'actualizar_comentario.html', {
        'formulario': formulario,
        'comentario': comentario
    })


# 4. LEER (BÚSQUEDA AVANZADA)
def buscar_comentario(request):
    if len(request.GET) > 0:
        formulario = BusquedaAvanzadaComentarioForm(request.GET)

        if formulario.is_valid():
            mensaje_busqueda = "Se ha buscado por los siguientes valores:\n"
            QS = Comentario.objects.select_related('aplicacion', 'usuario')

            texto = formulario.cleaned_data.get('texto')
            puntuaciones = formulario.cleaned_data.get('puntuaciones')
            fecha_desde = formulario.cleaned_data.get('fecha_desde')
            fecha_hasta = formulario.cleaned_data.get('fecha_hasta')
            aplicaciones = formulario.cleaned_data.get('aplicaciones')

            if texto:
                QS = QS.filter(Q(titulo__icontains=texto) | Q(texto__icontains=texto))
                mensaje_busqueda += f"Título o texto que contenga: {texto}\n"

            if puntuaciones:
                queryOR = Q(puntuacion=puntuaciones[0])
                for p in puntuaciones[1:]:
                    queryOR |= Q(puntuacion=p)
                QS = QS.filter(queryOR)
                mensaje_busqueda += f"Puntuaciones: {', '.join(puntuaciones)}\n"

            if fecha_desde is not None:
                QS = QS.filter(fecha_comentario__gte=fecha_desde)
                mensaje_busqueda += f"Fecha desde: {fecha_desde.strftime('%d/%m/%Y')}\n"

            if fecha_hasta is not None:
                QS = QS.filter(fecha_comentario__lte=fecha_hasta)
                mensaje_busqueda += f"Fecha hasta: {fecha_hasta.strftime('%d/%m/%Y')}\n"

            if aplicaciones:
                QS = QS.filter(aplicacion__in=aplicaciones).distinct()
                mensaje_busqueda += f"Aplicaciones seleccionadas: {aplicaciones.count()}\n"

            comentarios = QS.all()
            return render(request, 'resultado_busqueda_comentario.html', {
                'comentarios': comentarios,
                'mensaje_busqueda': mensaje_busqueda
            })
    else:
        formulario = BusquedaAvanzadaComentarioForm(None)

    return render(request, 'buscar_comentario.html', {'formulario': formulario})