mi_diccionario = {}
mi_diccionario = dict() #dict es el constructor

# clave : valor
mi_diccionario = {
    "nombre" : "Armando", 
    "edad" : 35, 
    "ciudad" : "New York", 
}

print(mi_diccionario.get("nombre")) #get devuelve el valor asociado a la clave
print(mi_diccionario.items())
print(mi_diccionario.keys())
print(mi_diccionario.values())
print(mi_diccionario)
print(mi_diccionario["nombre"])

mi_diccionario["profesion"] = "jijijas"
print(mi_diccionario) #si no existe el elemento, lo añade, si existe, lo reemplaza por el nuevo valor asignado

del mi_diccionario["profesion"] #del -> eliminar
print(mi_diccionario)

for k, v in mi_diccionario.items(): #con items se pueden gestionar los valores de mi diccionario
    print(f"La clave {k} y su valor {v}")

d = {'a' : '1', 'b' : 2, 'c' : 50}
# d.update({'a':24, 'b':2, 'c':3})
# d.popitem()
item = d.popitem()
print(item)
print(d)


