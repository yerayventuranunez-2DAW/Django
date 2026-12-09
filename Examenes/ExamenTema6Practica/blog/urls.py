from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    # --- PÁGINAS MENÚ DE LOS 4 CRUD (Por si hay 2 modelos) ---
    path('menu/crear/', views.menu_crear, name='menu_crear'),
    path('menu/eliminar/', views.menu_eliminar, name='menu_eliminar'),
    path('menu/actualizar/', views.menu_actualizar, name='menu_actualizar'),
    path('menu/leer/', views.menu_leer, name='menu_leer'),

    # --- MODELO 1: INTERVENCIÓN ---
    # 1. Crear
    path('intervencion/crear/', views.crear_intervencion, name='crear_intervencion'),
    # 2. Eliminar (Lista para elegir + Formulario deshabilitado de confirmación)
    path('intervencion/lista_eliminar/', views.lista_eliminar_intervencion, name='lista_eliminar_intervencion'),
    path('intervencion/eliminar/<int:intervencion_id>/', views.eliminar_intervencion, name='eliminar_intervencion'),
    # 3. Actualizar (Lista para elegir + Formulario de edición)
    path('intervencion/lista_actualizar/', views.lista_actualizar_intervencion, name='lista_actualizar_intervencion'),
    path('intervencion/editar/<int:intervencion_id>/', views.actualizar_intervencion, name='actualizar_intervencion'),
    # 4. Leer (Búsqueda avanzada)
    path('intervencion/buscar/', views.buscar_intervencion, name='buscar_intervencion'),

    # --- MODELO 2: COMENTARIO ---
    # 1. Crear
    path('comentario/crear/', views.crear_comentario, name='crear_comentario'),
    # 2. Eliminar
    path('comentario/lista_eliminar/', views.lista_eliminar_comentario, name='lista_eliminar_comentario'),
    path('comentario/eliminar/<int:comentario_id>/', views.eliminar_comentario, name='eliminar_comentario'),
    # 3. Actualizar
    path('comentario/lista_actualizar/', views.lista_actualizar_comentario, name='lista_actualizar_comentario'),
    path('comentario/editar/<int:comentario_id>/', views.actualizar_comentario, name='actualizar_comentario'),
    # 4. Leer (Búsqueda avanzada)
    path('comentario/buscar/', views.buscar_comentario, name='buscar_comentario'),
]