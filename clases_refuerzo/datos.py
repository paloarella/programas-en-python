#listas, métodos para manipular datos de manera eficiente
frutas = ["manzanas", "uvas", "fresas"]
mi_lista = [10, "Python", 3.14, True]
frutas.append("cereza") #Agrega un elemento al final
frutas.insert(2, "platano") #se inserta en la posición indicada
mas_frutas = ["sandia", "lucuma", "sandia"]
frutas.extend(mas_frutas) #agrega varios elementos a la vez, varias listas en una sola
frutas.remove("lucuma") #eliminar un elemento específico
frutas.pop(0) #elimina un elemento por su indice
posicion = frutas.index("sandia")
size=len(frutas) #contar el tamaño de una lista
frutas.sort()
print(frutas) #obtener la posicion/indice del elemento
print(size)
print(frutas.count("sandia")) #cuenta cuántas veces aparece un elemento
print(posicion)

numeros = [4,1,3,2]
numeros.sort() #ordenar la lista en orden ascendente
numeros.reverse() #invierte el orden de la lista
print(numeros)

original = [6,9,8,4]
copia = original.copy() #copiar una lista
print(copia)
datos = [5,10,15]
datos.clear()
print(datos)


#diccionarios, almancenan pares clave-valor, son mutables {}{}
persona = {
    "nombre":"carlos", 
    "edad":20,
    "ciudad":"cdmx"
}
print(persona)
print(persona.keys()) #claves
print(persona.values()) #valores
print(persona.items()) #elementos
print(persona.get("edad"))
print(persona.get("telefono", "no disponible")) #2 opciones, por si el atributo no existe
persona.update({"edad":30, "telefono":123456}) #añade/modifica
print(persona)
edad = persona.pop("edad") #elimina
print(edad)
print(persona)

producto = {
    "nombre":"laptop",
    "precio":800,
    "stock":10
}
print(producto)
producto["marca"] = "hp" #agregar un nuevo atributo
producto["precio"] = 1200
producto.pop("marca")
print(producto)


#tuplas, almacena una colección ordenada e inmutable
datos = ["Carlos", 25, 1.75, True]
print(datos[0])
print(type(datos))
lista = list(datos) #convertir tupla a lista para modificarla
lista.append("python") #añadiendo un nuevo elemento
datos = tuple(lista) #convirtiendo a tupla para regresarla a su estructura original
print(datos)
productos = (
    (101, "Laptop", 1200),
    (102, "Teléfono", 800),
    (103, "Tablet", 500)
)
#mostrar productos
for producto in productos:
    print(f"ID {producto[0]}, Nombre: {producto[1]}, Precio: ${producto[2]}")


#conjuntos/sets. almacenan valores únicos (no duplicados) y no ordenados
numeros = {1, 2, 3, 4, 5}
colores = {"rojo", "verde", "azul", "rojo"}
print(colores)

A = {1, 2, 3}
B = {3, 4, 5}
union = A.union(B)
interseccion = A.intersection(B) #&
diferencia = A - B
print(union)
print(interseccion)
print(diferencia)
