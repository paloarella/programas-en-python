from django.shortcuts import render, get_object_or_404
from .models import Product

# Crear vistas -> basadas en clases o funciones
# Donde se crea la lógica que tendrá la aplicación

def index(request):
    """ products = [
        {
            'id':1,
            'name':"Product1",
            'description':"Descripción del Producto 1",
            'price':9.99,
            'image':'img/Cosmetics-Preview1.jpg',
        },
        {
            'id':2,
            'name':"Product2",
            'description':"Descripción del Producto 2",
            'price':8.99,
            'image':'img/image-skincare-review.jpg',
        },
        {
            'id':3,
            'name':"Product3",
            'description':"Descripción del Producto 3",
            'price':7.99,
            'image':'img/pexels-photo.jpeg',
        },
        {
            'id':4,
            'name':"Product4",
            'description':"Descripción del Producto 4",
            'price':14.99,
            'image':'img/R.png',
        },
        {
            'id':5,
            'name':"Product5",
            'description':"Descripción del Producto 5",
            'price':19.99,
            'image':'img/skin-care-products.png',
        },
    ] """
    
    products=Product.objects.all() #trae todos los productos registrados en la base de datos
    return render(request, "index.html", {'products':products})

def detalles(request, pk): #busca el producto por el id en la bd
    product=get_object_or_404(Product, pk=pk)
    return render(request, "detalles.html", {'product': product})
