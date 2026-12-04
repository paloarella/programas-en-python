#declaramos las variables
mi_tupla = tuple()
mi_tupla = ()

mi_tupla = (10, "hola", 3.14, [1, 2, 3, 4])
print(type(mi_tupla))
print(mi_tupla)

# mi_tupla[2] = 2, error, son inmutables
mis_numeros = (23, 15, 67, 89)
print(mis_numeros)

#convertir tupla a lista para añadir un elemento, y volverla a convertir a tupla
lista_tupla = list(mis_numeros)
lista_tupla.append(29)
print(type(lista_tupla))

print(lista_tupla)
mi_tupla_conv = tuple(lista_tupla)
print(type(mi_tupla_conv))

#utilizando algunos métodos
t = (1, 2, 3, 4, 5, 2, 2)
print(t.count(2))
print(t.index(3))

# tupla[inicio:fin:paso], paso = salto de n en n 
subtupla = t[1:4] #índice 4 no lo imprime 1-3
print(subtupla)
subtupla2 = t[2:]
print(subtupla2)
subtupla3 = t[::2] #paso 2 en 2
print(subtupla3)
subtupla4 = t[::-1] #orden inverso
print(subtupla4)