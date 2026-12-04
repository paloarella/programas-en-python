from django.db import models
from django.urls import reverse

class Cliente(models.Model):
    nombre_completo=models.CharField(max_length=100)
    email=models.EmailField(unique=True) #no deben haber 2 correos iguales
    telefono=models.CharField(max_length=15)
    direccion=models.TextField()
    estado=models.BooleanField(default=True)

    def __str__(self):
        return self.nombre_completo

    def get_absolute_url(self):
        return reverse("core:home") #cuando se registre un nuevo cliente, se regresará a la pantalla de home
        # return reverse("model.detail", kwargs={"pk": self.pk})

class Categoria(models.Model):
    nombre=models.CharField(max_length=100)

    def __str__(self):
            return self.nombre

class Producto(models.Model):
    nombre=models.CharField(max_length=100)
    descripcion=models.TextField()
    precio=models.DecimalField(max_digits=10,decimal_places=2)
    stock=models.IntegerField()
    estado=models.BooleanField(default=True)
    categorias=models.ManyToManyField(Categoria, related_name='productos')

    def __str__(self):
        return self.nombre

    class Meta:
        ordering=['nombre'] #ordenar en orden ascendente

class Orden(models.Model):
    cliente=models.ForeignKey(Cliente,on_delete=models.CASCADE) #un cliente puede hacer muchos pedidos
    fecha=models.DateTimeField(auto_now_add=True) #el sistema lo gestionará
    total=models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    estado=models.BooleanField(default=True)

    def __str__(self):
        return f'Orden #{self.id} - Cliente: {self.cliente.nombre_completo}'

    class Meta:
            ordering=['id'] #ordenar en orden ascendente

class DetalleOrden(models.Model):
    orden=models.ForeignKey(Orden,on_delete=models.CASCADE) #argumento necesario CASCADE
    producto=models.ForeignKey(Producto, on_delete=models.CASCADE) #si se elimina la info, de igual manera se eliminará su perfil
    cantidad=models.IntegerField()
    precio_unitario=models.DecimalField(max_digits=10, decimal_places=2)
    estado=models.BooleanField(default=True) #permite hacer una eliminación lógica (desactivar)

    def __str__(self):
        return f'{self.cantidad} x {self.producto.nombre}'

    def subtotal(self):
        return self.cantidad * self.precio_unitario

class Perfil(models.Model):
    cliente=models.OneToOneField(Cliente, on_delete=models.CASCADE) #relación onetoone. un cliente, un perfil
    fecha_nacimiento=models.DateField(null=True, blank=True) #se puede dejar vacío
    genero=models.CharField(max_length=10, choices=[('M', 'Masculino'), ('F', 'Femenino')])
    preferencias=models.TextField(null=True, blank=True)

    def __str__(self):
        return f'Perfil de {self.cliente.nombre}'

class Proveedor(models.Model):
    cod_prov=models.AutoField(primary_key=True) #campo id personalizado
    nombre=models.CharField(max_length=100)
    descripcion=models.TextField()

    def __str__(self):
        return self.nombre
