"""
Definicion
def nombre_funcion(parametros):
    cuerpo de la funcion
    pass (marcador de posición, para marcar que está vacía la estructura)
"""

def mi_primer_funcion():
    pass 
mi_primer_funcion()

def sumar(a, b):
    return a+b
print(sumar(5, 2)) #7

def saludar(nombre):
    print(f"hola {nombre}")
saludar("yooo") #hola yooo

def mensaje_bienvenida(nombre):
    salida = f"Hola {nombre} qué tal el día de hoy"
    return salida
print(mensaje_bienvenida("tuu")) #Hola tuu qué tal el día de hoy

def saludar_invitado(nombre = "Invitado"):
    salida = f"Hola {nombre}"
    return salida
print(saludar_invitado("Invitadxxx")) #Hola Invitadxxx
#si no hay valor en la llamada a función, se toma el valor del parámetro predeterminado en la definción

def externa():
    def interna():
        return "Soy la funcion interna"
    return "Soy la funcion externa"
print(externa()) #Soy la funcion externa
#funcion interna llama a funcion externa

suma = lambda x, y : x + y
print(suma(3, 5)) #8

def multiplicar_ahora(x, y):
    """Multiplica 2 números y devuelve el resultado"""
    return x*y
print(multiplicar_ahora(3, 8)) #24

def calculadora_minima(x, y):
    def suma(a, b):
        return a + b
    def resta(a, b):
        return a - b
    def mult(a, b): 
        return a * b
    def divis(a, b):
        return a // b
    return suma(x, y), resta(x, y), mult(x, y), divis(x, y)
resultado_suma, resultado_resta, resultado_mult, resultado_div = calculadora_minima(10, 6)
print(f"El resultado de la suma es: {resultado_suma}") #El resultado de la suma es: 16
print(f"El resultado de la resta es: {resultado_resta}") #El resultado de la suma es: 16
print(f"El resultado de la multiplicación es: {resultado_mult}") #El resultado de la multiplicación es: 60
print(f"El resultado de la división es: {resultado_div}") #El resultado de la división es: 1
