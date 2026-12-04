#inicializar el inventario
#un diccionario dentro de otro diccionario

inventario = {
    'Manzanas' : {'cantidad' : 100, 'precio' : 0.5},
    'Plátanos' : {'cantidad' : 150, 'precio' : 0.3},
    'Naranjas' : {'cantidad' : 80, 'precio' : 0.4},
}

def listar_inventario(inventario):
    for nombres, detalles in inventario.items():
        print(f"Producto: {nombres}, Cantidad: {detalles['cantidad']}, Precio: ${detalles['precio']}")
listar_inventario(inventario)
#recorre cada producto(nombres = clave) y su info(detalles = valor -> diccionario interno con cantidad y precio)

def agregar_producto(inventario, nombre, cantidad, precio):
    if nombre in inventario:
        inventario[nombre]['cantidad'] += cantidad #inventario[nombre] accede al valor asociado a la clave. Accede al diccionario interno y toma el valor clave 'cantidad'
    else:
        inventario[nombre] = {'cantidad': cantidad, 'precio': precio}
agregar_producto(inventario, 'Peras', 40, 0.8)
listar_inventario(inventario)
#si el producto ya existe, suma la cantidad a la actual. si no, lo crea con la cantidad y el precio dados

def eliminar_producto(inventario, nombre):
    if nombre in inventario:
        del inventario[nombre]
    else:
        print("El producto no existe")
eliminar_producto(inventario, 'Naranjas')
listar_inventario(inventario) 
#elimina el producto si existe, muestra un mensaje si no se encuentra

def actualizar_cantidades(inventario, nombre, cantidad):
    if nombre in inventario:
        inventario[nombre]['cantidad'] = cantidad
    else:
        print("El producto no existe")
actualizar_cantidades(inventario, 'Plátanos', 130)
listar_inventario(inventario)
#cambia directamente la cantidad de un producto específico

def consultar_producto(inventario, nombre):
    if nombre in inventario:
        producto = inventario[nombre]
        return producto ['cantidad'], producto['precio']
    else:
        return "El producto no existe" #return devuelve uno o varios valores
producto = input("Ingrese el nombre del producto: ").strip().title()
cantidad, precio = consultar_producto(inventario, producto)
print(f'Cantidad: {cantidad}, Precio: {precio}')

#devuelve una tupla con la cantidad y precio, si no existe devuelve un mensaje