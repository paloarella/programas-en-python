"""
Sistema de registro de ventas
    - Guardar cada venta (con detalles del producto, cantidad y precio) en un archivo de texto
    - Mostrar en un reporte
    - Cada vez que se realice una venta, registrarlo en el archivo de texto 'ventas.txt'   

Funciones definición: 

def mostrar_mensaje(nombre):
    return f"Bienvenido al curso de python {nombre}"

print(mostrar_mensaje("Paloma"))
"""

#with permite abrir y cerrar archivo, no olvidar los dos puntos y seguido
def registrar_venta(producto, cantidad, precio):
    with open('ventas.txt', 'a') as archivo: # 'a' -> agrega sin borrar lo anterior
        total = cantidad * precio
        archivo.write(f"Producto: {producto}, Cantidad: {cantidad}, Precio: {precio}, Total: {total}\n")
    print(f"Venta registrada: {producto}, {cantidad} unidades, ${total:.2f} total")

registrar_venta("Lapiz", 3, 0.50)
registrar_venta("Cuaderno", 5, 1.50)


