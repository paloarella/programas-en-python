from django.shortcuts import render
from rest_framework import viewsets
from .models import Producto
from .serializers import ProductoSerializer

class ProductoViewSet(viewsets.ModelViewSet):
    """
    retrive: Retorna un producto específico 
    list: Retorna la lista de todos los productos
    create: Crea un nuevo producto
    delete: Elimina un producto
    partial_update: Actualiza un producto parcialmente
    update: Actualiza un producto completamente
    """
    queryset=Producto.objects.all()
    serializer_class=ProductoSerializer

