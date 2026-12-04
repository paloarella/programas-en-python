from django.urls import path
from .views import index, detalles

#gestionamos las rutas que tendrá el proyecto
urlpatterns = [
    path('', index, name = "index"),
    path('detalles/<int:pk>/', detalles, name="detalles"), #<pasar parámetros de views.py>, nombre de la ruta es name
]