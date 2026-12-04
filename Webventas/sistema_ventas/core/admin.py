from django.contrib import admin
from .models import Cliente, Categoria, Producto, Orden, DetalleOrden #modelos del core/models.py

#registrar modelos para que aparezcan en el panel de admin
admin.site.register(Cliente)
admin.site.register(Categoria)
admin.site.register(Producto)
admin.site.register(Orden)
admin.site.register(DetalleOrden)