class Animal: #clase base
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    def hacer_sonido(self):
        raise NotImplementedError("Este Método debe de ser reescrito por la subclase") #excepción para utilizar polimorfismo
    def __str__(self): #representación en forma de cadena, útil para imprimir objetos
        return f"{self.nombre}, {self.edad} años"
class Perro(Animal): #subclase 1/3
    def hacer_sonido(self):
        return 'Ladrido' #sobreescriben el método hacer sonido
class Gato(Animal): #subclase 2/3
    def hacer_sonido(self):
        return "Maullido"
class Vaca(Animal): #subclase 3/3
    def hacer_sonido(self):
        return 'Mugido'

#función que acepte un objeto de tipo animal y llame al método hacer_sonido
def hacer_sonido_animal(animal):
    print(f"{animal} hace: {animal.hacer_sonido()}")
#crear instancias de las subclases    
mi_perro = Perro(nombre="Red", edad=12)
mi_gato = Gato(nombre="Felix", edad=20)
mi_vaca = Vaca(nombre="Blanca", edad=7)

#usar polimorfismo para llamar al método hacer_sonido en diferentes tipos de animales
hacer_sonido_animal(mi_perro)
hacer_sonido_animal(mi_gato)
hacer_sonido_animal(mi_vaca)

