"""
[expresión for elemento in iterable if condicion]
- for itera sobre cada elemento de la lista
- if condición filtra elementos para que la condición sea True, opcional
"""

#usando comprensión de listas
cuadrados = [x**2 for x in range(10)]
print(cuadrados) #cuadrados del 0-9
print(type(cuadrados)) 

#método tradicional
cuadrados = []
for x in range(10): 
    cuadrados.append(x**2)
print(cuadrados)

#usando comprensión de listas
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
pares = [x for x in numeros if x%2 == 0]
print(pares) #números pares

#método tradicional
pares = []
for x in numeros:
    if x % 2 == 0:
        pares.append(x)
print(pares)

#usando comprensión de listas
palabras = ["Python", "Django", "Flask"]
longitudes = [len(palabra) for palabra in palabras]
print(longitudes) #cantidad caracteres c/ palabra

#método tradicional
longitudes = []
for palabra in palabras:
    longitudes.append(len(palabra))
print(longitudes)