"""
def nombre_funcion(parametros):
    #bloque de codigo
    return resultado
nombre_funcion() #devolver/llamar la funcion
"""
def saludar():
    mensaje = "Hola"
    return mensaje
print(saludar())

def sumar(a, b):
    resultado = a + b
    return resultado
print(sumar(3, 2))

def area_cuadrado(lado):
    return lado * lado
a = area_cuadrado(4)
print(f"El área del cuadrado es: {a}")

def mayor_edad(edad):
    if edad >= 18:
        return True
    else:
        return False
print(mayor_edad(18))

def calcular_precio_total(cant, prec, nom="PC"):
    total = prec * cant
    return f"El total a pagar por el producto {nom} es ${total}" 
print(calcular_precio_total(2,100.2))
print(calcular_precio_total(5,100.5, "Laptop"))

def datos_personales():
    nombre = "Armando"
    edad = 42
    ciudad = "México"
    return nombre, edad, ciudad
n, e, c = datos_personales()
print(f"El nombre de la persona es: {n}, tiene {e} años, y reside en {c}")

def rectangulo(a, b):
    area = b *a
    perimetro = 2 * (a + b)
    return area, perimetro
a, p = rectangulo(5, 4)
print(f"El perimetro del rectangulo es: {p} y su area es {a}")

"""
Ejercicio compras
"""
productos = {
    "001":{"nombre":"Pan","precio":1.5},
    "002":{"nombre":"Leche","precio":2.0},
    "003":{"nombre":"Queso","precio":4.5}
}

def calcular_venta(codigo, cantidad):
    if codigo in productos:
        nombre = productos[codigo]["nombre"]
        precio = productos[codigo]["precio"]
        subtotal = float(precio) * float(cantidad)
        iva = subtotal * 0.16
        total = subtotal - iva
        return nombre, precio, subtotal, iva, total
    else:
        return "El producto no existe, no está disponible", 0, 0, 0, 0

#programa principal
codigo = input("Código del producto: ")
cantidad = input("Cuántos elementos son: ")
nombre, precio, subtotal, iva, total = calcular_venta(codigo, cantidad)
print(f"\n Producto: {nombre}, Precio: ${precio}, Subtotal: ${subtotal}, IVA aplicado: {iva}, Total: ${total}")

"""
Interfaz gráfica
"""
import tkinter as tk

def saludar():
    nombre = entrada.get()
    saludo.config(text=f"Hola, {nombre}")

#ventana principal
ventana = tk.Tk()
ventana.title("Bienvenidos a SuperMercado GYZ")
ventana.geometry("250x150")

#entrada de texto
entrada = tk.Entry(ventana)
entrada.pack(pady=10)

#botón
boton = tk.Button(ventana, text="Saludar", command=saludar) #command llama a la función
boton.pack()

#etiqueta donde se mostrará el saludo
saludo = tk.Label(ventana, text="")
saludo.pack(pady=10)
#ejecutar la ventana
ventana.mainloop()
