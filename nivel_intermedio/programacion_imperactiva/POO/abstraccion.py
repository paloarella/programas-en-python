"""
ABSTRACCIÓN
Generalmente se utilizan para definir una interfaz común que debe de ser implementada por las 
subclases de una clase abstracta -> Permiten diseñar sistemas + flexibles y extensibles.
Biblioteca estándar llamada ABC (Asbtract Base Classes) que proporciona las herramientas/características 
necesarias para poder trabajar/aplicar con este tipo de clases/caract. 

clase astracta -> clase que no se puede instanciar directamente y puede contener 1 o más métodos abstractos
y se define utilizando la clase ABC del módulo ABC

método abstracto -> método que no tiene implementación en la clase base abstracta y que debe de ser
implementado en la clase base concreta
"""
from abc import ABC, abstractmethod
import math

class Forma(ABC): #hereda ABC
    @abstractmethod
    def calcular_area(self):
        """Método abstracto para calcular el área de la forma"""
        pass
    def __str__(self):
        """Método para representar la forma como una cadena"""
        return f"{self.__class__.__name__} con area: {self.calcular_area()}"
class Circulo(Forma): #hereda de circulo
    def __init__(self, radio): #constructor
        self.radio = radio
    def calcular_area(self):
        """Calcula el area del Circulo"""
        return math.pi * self.radio ** 2
class Rectangulo(Forma):
    def __init__(self, ancho, alto):
        self.alto = alto   
        self.ancho = ancho
    def calcular_area(self):
        """Calcular el area del rectangulo"""
        return self.ancho * self.alto
class Triangulo(Forma):
    def __init__(self, base, alto):
        self.alto = alto
        self.base = base
    def calcular_area(self):
        """Calcular Area del Triangulo"""
        return (self.alto * self.base ) / 2
#funcion que acepte un objeto de tipo Forma y muestre área
def mostrar_area(forma):
    print(forma)
#crear instancias de las subclases
mi_circulo = Circulo(radio = 5)
mi_rectangulo = Rectangulo(ancho=5, alto=10)
mi_triangulo = Triangulo(base=3, alto=6)

#utilizando polimorfismo
mostrar_area(mi_circulo)
mostrar_area(mi_rectangulo)
mostrar_area(mi_triangulo)