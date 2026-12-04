conjunto = {1, 2, 3, 4}
conjunto2 = set([1, 2, 3, 4])
print(type(conjunto))
print(type(conjunto2))

#utilizando métodos de conjuntos

conjunto.add(5) #añade un elemento al set
print(conjunto)
conjunto.remove(1) #elimina de acuerdo al índice dado
print(conjunto) #{2, 3, 4, 5}
conjunto.remove(2) #elimina de acuerdo al valor dado
print(conjunto) #{3, 4, 5}
elem_rand = conjunto.pop() #elimina un valor random del conjunto
print(elem_rand) #3
print(conjunto)

frutas = {'manzana', 'banana', 'pera', 'naranja'} #no son ordenados, son dinámicos
citrus = {'naranja', 'limon', 'toronja'}
print(frutas)
print(frutas.union(citrus)) #imprime ambos conjuntos en uno solo, {'banana', 'naranja', 'limon', 'pera', 'toronja', 'manzana'}
print(frutas.intersection(citrus)) #imprime únicamente los elementos que se repiten en ambos conjuntos, {'naranja'}
print(frutas.difference(citrus)) #imprime los elementos que no se repite en el conjunto citrus, {'banana', 'pera', 'manzana'}

conjunto1 = {1, 2, 3}
conjunto3 = {3, 4, 5}
diferencia = conjunto1 - conjunto3
print(diferencia)

dif_simetrica = conjunto1.symmetric_difference(conjunto3)
print(dif_simetrica)


'''
con operadores
#union -> frutas | citrus
#intersection -> frutas & citrus
#difference -> frutas - citrus
#symetric_difference -> frutas ^ citrus
'''


