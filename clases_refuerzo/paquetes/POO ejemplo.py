class Cursos: #clase, molde o plantilla con datos y atributos
    #constructor __init__: sirve para inicializar los atributos del objeto
    def __init__(self, nombre, precio, nivel):
        self.nombre = nombre #atributos de la clase
        self.precio = precio
        self.nivel = nivel
    #métodos son acciones que puede realizar el objeto
    def nombrecurso(self): #self debe de ir siempre para utilizar los métodos y atributos de cada clase
        return f"Hola, el nombre del curso es: {self.nombre} y el precio es: {self.precio}"
    def __str__(self): #método mágico/especial
        return f"El Nivel del curso {self.nombre} es: {self.nivel}"
    def descuento_curso(self):
        if self.precio > 1000:
            return f"El curso de {self.nombre} tiene 20% de descuento"
        else:
            return f"El curso de {self.nombre} no tiene descuento por ahora"

curso1 = Cursos(nombre = "Python", precio = 3000, nivel = "intermedio") #objeto, se instancian de la plantilla (toman todas las caract de la plantilla)
curso2 = Cursos(nombre = "Django", precio = 1000, nivel = "basico") #permiten reutilizar la plantilla y no tener que crear variables por separado
print(curso1)
print(curso1.__dict__)
print(curso2.__dict__)
print(curso1.nombrecurso()) #si no está self, se utiliza este método, si no, no se utiliza
print(curso2.descuento_curso())

"""
Herencia - La clase hija/subclase hereda atributos y métodos de la clase padre/superclase
reutilizar código, sobreescribir
"""
#clase base
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre
    def hablar(self):
        return f"El animal hace un sonido"
#clase derivada
class Perro(Animal): #hereda de Animal
    def hablar(self):
        return f"{self.nombre} dice Guau!"
class Gato(Animal):
    def hablar(self): #método propio
        return f"{self.nombre} dice Miau!" #método heredado sobreescrito
#crear objetos de las clases derivadas
perro = Perro("Fido")
gato = Gato("Xantolo")
#llamar a sus métodos
print(perro.hablar())
print(gato.hablar())

#herencia múltiple
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre
    def hablar(self):
        return f"El animal hace un sonido"
class Volador:
    def volar(self):
        return "El animal puede volar"
#clase derivada que utilizará herencia múltiple
class Murcielago(Animal, Volador):
    def __init__(self, nombre):
        Animal.__init__(self,nombre) #generalmente las propiedades no se sobreescriben, son los métodos
murcielago = Murcielago("Drácula")
#llamar a los métodos heredados
print(murcielago.hablar())
print(murcielago.volar())