"""
Diccionarios comprensión
{clave_expr : valor_expr for item in iterable if condicion}

condicion -> opcional
crea una clave con clave_expr y un valor con valor_expr
"""
cuadrados = {x: x**2 for x in range (5)} #se genera un diccionario donde las claves son los números 0-4
print(cuadrados)

cuadrados_pares = {x: x**2 for x in range (10) if x%2 == 0}
print(cuadrados_pares)

#invertir claves y valores en un dicionario
diccionario = {'a': 1, 'b': 2, 'c': 3, 'd': 4}
invertido = {v:k for k, v in diccionario.items()} #se utiliza items para obtener pares clave-valor del diccionario
print(invertido) #se intercambian los valores poniendo clave como valor y valor como clave
#Si hay valores duplicados, al invertir perderás datos porque las claves no pueden repetirse.

tuplas = [('a', 1), ('b', 2), ('c', 3)] #tupla dentro de una lista
diccionario = {k: v for k, v in tuplas}
claves = ['x', 'y', 'z']
diccionario2  = {clave : 0 for clave in claves} #asigna el valor 0 en la clave de cada valor 
print(diccionario2)

