"""
conceptos clave para trabajar con archivos:
"r" -> leer(error si no existe)
"w" -> escribir (crea o sobrescribe)
"a" -> agregar (añade al final)
"r+" -> leer y escribir
close() -> cerrar el archivo. with open() -> cerrar auto
read(), readline(), readlines() -> leer contenido 
write(), writelines() -> escribir contenido
"""

try:
    with open("datos.txt","r") as archivo: 
    #(nombre archivo c/extensión, cómo lo quieres trabajar/qué quieres hacer)
        lineas = [linea.strip().split(",") for linea in archivo] #comprensión de listas
        #strip elimina los espacios en blanco, split separa los valores por coma en listas
        contenido = archivo.read() #leer archivo
        print("Contenido del archivo:")
        print(contenido)
        print("Lista de listas:")
        print(lineas)
except Exception as e:
    print(f"Ocurrió un error {e}")
except FileNotFoundError:
    print("Error el archivo no existe, checa la nomenclatura o su ubicación")
finally:
    print("Deberás cerrar el archivo para que no se quede en memoria, si no utilizas with open()")

def cargar_productos(archivo):
    """
    carga los productos desde un archivo y los convierte en una lista de diccionario
    """
    try:
        with open(archivo, "r") as file:
            lineas = [linea.strip().split(",") for linea in file] #recorrer cada dato de la lista
            encabezados = lineas[0] #extrayendo la primera línea del archivo como encabezado
            productos = [dict(zip(encabezados,linea)) for linea in lineas[1:]] 
            #convirtiendo en diccionario, zip(clave,valor)
        return productos
    except FileNotFoundError:
        print("Error el archivo no existe")
        return []
    except Exception as e:
        print(f"Ocurrió un error {e}")
        return []  
print("Lista de diccionarios:")
print(cargar_productos("datos.txt"))

def buscar_producto_por_id(productos, id_busqueda):
    """
    busca un producto por su id y devuelve sus datos
    """
    for producto in productos:
        if producto["ID"] == str(id_busqueda):
            return producto
    return None
#cargar productos en una lista de diccionarios
productos = cargar_productos("datos.txt")

#bucle para varias busquedas
while True:
    #buscar el producto por su id
    id_producto = input("\nIngrese el ID del producto a buscar, salir para terminar el programa: ")
    if id_producto.lower() == "salir":
        print("\nSaliendo del programa")
        break
    producto_encontrado = buscar_producto_por_id(productos,id_producto)

    #mostrar resultados
    if producto_encontrado:
        print(f"\nEl producto fue encontrado: {producto_encontrado}")
        for clave, valor in producto_encontrado.items():
            print(f"{clave}: {valor}")
    else:
        print("\nProducto no encontrado")