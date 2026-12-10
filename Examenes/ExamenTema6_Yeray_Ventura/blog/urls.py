from django.urls import path,  re_path
from . import views


urlpatterns = [
   path('', views.index, name='index'),
   path('menu/actualizar/', views.menu_actualizar, name='menu_actualizar'),
   path('promociones/', views.promociones, name='promociones'),
   path('promociones/lista_eliminar/', views.lista_eliminar_promociones, name='lista_eliminar_promociones'),
   path('promociones/eliminar/<int:promocion_nombre>/', views.eliminar_promociones, name='eliminar_promociones'),
   path('promocion/crear/', views.crear_promocion, name='crear_promocion'),
]