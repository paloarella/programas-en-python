"""
Métodos de instancia -> self para acceder a Met y Atr. se definen sin decoradores y en una parte específica de la clase 
"""
class Circulo:
    def __init__(self, radio): #constructor que inicializa el atributo radio
        self.radio = radio
    def area(self): #método área que calcula el área de radio de tipo método instancia, utilizando la palabra reservada self
        import math
        return math.pi * (self.radio ** 2)
    def cambiar_radio(self, n_radio):
        self.radio = n_radio
mi_circulo = Circulo(4)
print(f"Area del circulo: {mi_circulo.area()}")
mi_circulo = Circulo(5)
print(f"Area nueva del circulo: {mi_circulo.area()}")

"""
Métodos de Clase -> se define con decorador @classmethod/cls(para acceder a Atr y Met) y operan sobre la clase en sí
"""
class Circulo:
    pi = 3.14159
    def __init__(self, radio):
        self.radio = radio
    @classmethod
    def crear_unidad(cls):
        return cls(1) #crea un círculo con radio 1
    def area(self):
        return Circulo.pi * (self.radio ** 2)
#crear un objeto usando el método de clase
circulo_unidad = Circulo.crear_unidad()
print(f"AREA DEL CIRCULO UNIDAD {circulo_unidad.area()}")

"""
Métodos estáticos -> decorador staticmethod, se comportan como funciones normales, no tienen acceso a Atr y Met, aunque están dentro del contexto de la clase
"""
class Calculadora: #se pueden llamar directamente en la clase sin crear una instancia
    @staticmethod
    def sumar(a,b):
        return a+b
    @staticmethod
    def restar(a,b):
        return a-b
#llamar a los métodos estáticos
print(f"Suma {Calculadora.sumar(5,3)}, Resta {Calculadora.restar(7,2)}")