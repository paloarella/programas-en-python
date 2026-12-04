"""
Eliminar duplicados de una lista de valores
"""

lista = [1, 2, 2, 3, 4, 4, 5]
conjunto = set(lista) #convierte lista en conjunto para utilizar sus características
lista_sin_dup = list(conjunto)
print(conjunto)

for numero in lista_sin_dup:
    print(numero) #imprime cada elemento del duplicado

"""
Encontrar elementos comunes en dos conjuntos
"""
def elementos_comunes (conjunto1, conjunto2):
    return conjunto1.intersection(conjunto2) # o conjunto1 & conjunto2

#ejemplo de uso
conjunto1 = {1, 2, 3, 4, 5}
conjunto2 = {4, 5, 6, 7, 8}

comunes = elementos_comunes(conjunto1, conjunto2)
print(comunes)
