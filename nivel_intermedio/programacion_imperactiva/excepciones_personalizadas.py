"""
raise - se utiliza para lanzar excepciones de forma explícita, y puede ser utilizado para manejar
errores de código o para controlar el flujo del programa

assert - se utiliza para comprobar condiciones que deberían de ser verdaderas en tiempo de desarrollo
puede ayudar a detectar errores en etapas tempranas
"""
#definición de la excepción personalizada
class MiError(Exception):
    def __init__(self, mensaje):
        super().__init__(mensaje)
#función que lanza la excepción personalizada
def verificar_edad(edad):
    if edad <= 0:
        raise MiError("La edad no puede ser negativa")
    return edad
#ejecución de la función / manejo de excepciones
try:
    print(verificar_edad(25))
    print(verificar_edad(-5)) #lanzar error
except MiError as e:
    print(f"Error: {e}")

def dividir(a, b):
    if b == 0:
        raise ZeroDivisionError("No se puede dividir entre cero")
    return a/b
try:
    resultado = dividir(10, 0)
except ZeroDivisionError as e:
    print(f"Error: {e}")

def calcular_media_lista(lista):
    assert len(lista) > 0, "La lista no puede estar vacía" #lado falso
    return sum(lista) / len(lista) #lado verdadero
try:
    print(calcular_media_lista([1,2,5,6]))
    print(calcular_media_lista([])) #lanza assertionerror
except AssertionError as e:
    print(f"Error: {e}")

try:
    edad = int(input("Ingrese la edad: "))
    assert edad > 0, "Error: la edad no puede ser negativa"
    print("Edad ingresada correctamente")
except (ValueError, AssertionError) as e:
    print(f"Error: {e}")
    
