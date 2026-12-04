#escribir un programa que pida al usuario dos números, los sume y muestre su resultado
def ejercicio1():
    num1=float(input("Ingrese el primer número:"))
    num2=float(input("Ingrese el segundo número:"))

    suma=num1+num2
    print(f"La Suma de los Números es {suma}")

#crear un programa que permita agregar productos a una lista y calcular el total acumulado
def ejercicio2(): #Inicializar la lista de productos y el total acumulado
    productos=[]
    total_acumulado=0.0
    
    while True: 
        #Solicitar el nombre del producto
        nombre_producto=input("Ingresar el nombre del producto (o 'salir') para terminar:")
        #Salir del bucle si el usuario escribe salir
        if nombre_producto.lower()=='salir':
            break
        #Solicitar el precio del producto
        precio_producto=float(input("Ingrese el precio del producto: "))
        #Agregar el producto a la lista
        productos.append((nombre_producto, precio_producto))
        #Sumar el precio al total acumulado
        total_acumulado += precio_producto
    print("\n Lista de Productos")
    for producto in productos:
        print(f"Producto: {producto[0]}, Precio: ${producto[1]:.2f}")
    print(f"\n Total Acumulado: ${total_acumulado:.2f}")

if __name__ == "__main__":
    print("Ejecutando Ejercicio 1")
    ejercicio1()
    print("Ejecutando Ejercicio 2")
    ejercicio2()
