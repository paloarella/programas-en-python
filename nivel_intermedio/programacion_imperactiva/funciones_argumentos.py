"""
Argumentos posicionales
"""
def suma_valores(a, b):
    return a + b
resultado1 = suma_valores(5, 8)
print(f"Resultado de la función: {resultado1}")

"""
Argumentos nombrados (con nombres)
"""
def describir_persona(nombre, edad):
    return f"{nombre} tiene {edad} años" 
#para poder utilizar la función, debo llamar a la función
resultado2 = describir_persona(edad = 20, nombre="Paloma") #orden invertido de parámetros
print(resultado2)

"""
Argumentos por defecto
"""
def mensaje_bienvenida(nombre, saludo = "hola"):
    return f"{saludo} {nombre}"
resultado3 = mensaje_bienvenida("elvia")
resultado4 = mensaje_bienvenida("sarahi", "buenos dias")
print(resultado3)
print(resultado4)

""""
Argumento de variable
*args = captura múltiples argumentos posicionales en una tupla
**kwargs = captura múltiples argumentos nombrados en un diccionario
"""
def sumar_valores(*args): 
    return sum(*args) #todos los argumentos que yo pase, los va a sumar
resultado5 = sumar_valores([1, 2, 3, 4, 5, 6])
print(f"La suma utilizando args es: {resultado5}")

def mostrar_info(**kwargs):
    for clave, valor in kwargs.items():
        print(f"clave {clave}: valor {valor} ")
mostrar_info(nombre = "Palo", edad = 22, ciudad = "CDMX")    

"""
Combinar argumentos
1. Argumentos posicionales
2. Argumentos por defecto
3. *args, **kwargs
"""
def ejemplo_combinacion(a, b = 5, *args, **kwargs):
    print(f"a : {a}, b: {b}") #a : 1, b: 2
    print("args", args) #args (3, 4)
    print("kwargs", kwargs) #kwargs {'x': 10, 'y': 10}
ejemplo_combinacion(1, 2, 3, 4, x = 10, y = 10)
