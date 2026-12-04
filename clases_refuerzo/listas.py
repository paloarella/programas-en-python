"""
1. es un tipo de estructura de datos que permite almacenar multiples elementos en un objeto
-son ordenadas
-son mutables (modificables)
-pueden contener elementos de diferentes tipos
-poseen métodos que ayudan a simplificar su uso
"""
frutas = ["Platanos", "Uvas", "Manzanas", "Sandias"]
print(frutas[3]) 
print(frutas[1:]) #con rango
#lista[inicio:fin:paso]

numeros = [10, 20, 30, 40, 50, 60, 70]
print(numeros[0::2]) #de 2 en 2
print(numeros[::-1]) #de atrás para adelante
print(numeros[-3:]) #los últimos 3

dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
#solo días laborales
dias_laborales = dias[:5]
print(dias_laborales)
dias_no_laborales = dias[-2:]
print(dias_no_laborales)

#print lista
#enumerate convierte la lista en tuplas (con índice y valor)
for indice, dia in enumerate(dias):
    print(f"Indice {indice}: {dia}")

#imprimir métodos principales de la lista -> clear, remove, pop, sort, append, reverse, init, inverse, etc...
print(dir(dias))
"""
2. ejemplos métodos principales de listas
"""
numeros.append(100) #agrega un elemento al final
numeros.insert(1,200) #inserta un elemento en la posición indicada
numeros.remove(200) #elimina el primer elemento indicado
numeros.pop(0) #elimina y devuelve el elemento en la posición
numeros.sort() #ordena la lista (por defecto de menor a mayor)
numeros.reverse() #invierte el orden de la lista
aparición = numeros.count(50) #cuenta cuántas veces aparece un elemento/variable en la lista
posicion = numeros.index(50) #devuelve la posición del primer elemento indicado que encuentre
numeros.clear() #[] elimina todos los elementos de la lista
size = len(numeros) #cuenta los elementos que tiene la lista
print(numeros)
print(aparición)
print(posicion)
print(size)

"""
3. Ejercicio 1 listas - Gestión de tareas pendientes
"""
tareas = ["Enviar correo a Juan", "Comprar víveres", "Llamar al médico"]
#agregar una tarea al final
tareas.append("Preparar presentación")

#listas tareas del día
def lista_tareas(): #función para recorrer lista de tareas
    print("Listado de Tareas: ")
    for indice, tarea in enumerate(tareas):
        print(f"{indice} - {tarea}")
lista_tareas()

#marcar la primera tarea como completada y eliminar de la lista
tareas.pop(0)
#insertar una tarea urgente al inicio de la lista
tareas.insert(0, "Pagar factura")
lista_tareas()
#mostrar tareas pendientes

"""
4. Ejercicio 2 listas - Lista de compras
"""
compras = ["pan", "huevo", "leche", "mantequilla"]

def lista_compras(): #función para recorrer lista de compras
    print("Lista de compras: ")
    for indice, compra in enumerate(compras):
        print(f"{indice} - {compra}")
lista_compras()

#agregar múltiples/extra elementos a la lista
compras.extend(["queso", "jamon", "jugo"])
compras.sort()
lista_compras()

def eliminar_elemento(elemento):
    if elemento in compras:
        compras.remove(elemento)
    else:
        print("Elemento no encontrado en la lista de compras")
eliminar_elemento("queso")
lista_compras()

"""
5. Ejercicio 3 listas - Playlist
"""
playlist = ["Song A", "Song B", "Song C", "Song D"]
#encontrar la posición
indice = playlist.index("Song C") #saber en cuál posición se encuentra un elemento
print(indice)

for cancion in playlist:
    print(f" - {cancion}")
ultima_cancion = playlist.pop()
veces = playlist.count("Song B")
print(f"\nLa última canción eliminada fue {ultima_cancion}")
print(f"Song C se encuentra en la posición: {indice}")
print(f"Song B aparece {veces} veces en la lista")
