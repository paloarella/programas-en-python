from django.db import models

class User(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(unique=True) #no pueden haber 2 correos iguales
    password=models.CharField(max_length=100)
    
    def __str__(self): #método para que regrese nombre de cada usuario cada vez que yo ingrese datos en la clase
        return self.name
