from collections import Counter #counter va a permitir contar cuántas veces aparece una palabra
#función que recibe una cadena de palabras y que cuebta cuántas palabras tiene
def contar_palabras(texto):
    palabras = texto.lower().split()
    frecuencia = Counter(palabras)
    return dict(frecuencia)
texto = "Python es genial y aprender python es divertido"
print(contar_palabras(texto))

#def invertir lista
valores = [1,2,3,4,5,6]
valores.reverse()
print(valores)
def invertir_lista(lista):
    lista_invertida=[]
    for i in range(len(lista)-1, -1, -1): 
    #len(lista)-1 devuelve el último índice de la lista, -1 no va a incluir el índice inferior, -1 indica que vamos hacia atrás
        lista_invertida.append(lista[i])
    return lista_invertida
numeros = [1,2,3,4,5]    
print(invertir_lista(numeros))

#fusionar listas
def fusionar_listas(claves, valores):
    return dict(zip(claves, valores)) #zip se utiliza para fusionar listas, para combinarlas
nombres = ["nombre", "edad", "ciudad"]
datos = ["Armando", 30, "Lima"]
print(fusionar_listas(nombres, datos))

#encontrar num max (de 2 formas)
numeros = [4, 8, 1, 15, 23, 42, 10]
maximo = max(numeros) #con max
print(f"El número más alto de la lista es: {maximo}")
def encontrar_numero(lista): #con una función, bucles y condicionales
    maximo = lista[0] #suponiendo que el primer número es el mayor
    for num in lista:
        if num > maximo:
            maximo = num #si encontramos un número mayor, lo actualizamos, se va a retornar el número más grande
    return maximo
print(f"El número máximo es: {maximo}")

#agregar empleados
empleados = {} #definición del diccionario
def agregar_empleados(): #función para agregar empleados
    codigo = input("Codigo del empleado: ")
    nombre = input("Nombre del empleado: ")
    salario_base = float(input("Salario base: "))
    bonificacion = float(input("Bonificación: "))
    empleados[codigo] = {
        "nombre" : nombre,
        "salario_base" : salario_base,
        "bonificacion" : bonificacion
    }
    print(f"Empleado {nombre} agregado correctamente")
    print(empleados)

def calcular_sueldo(empleado):
    salario_base = empleado["salario_base"]
    bonificacion = empleado["bonificacion"]
    descuento = float(salario_base) * 0.2
    sueldo_neto = float(salario_base) + float(bonificacion) - float(descuento)
    return sueldo_neto, descuento

def generar_boleta():
    codigo = input("Codigo del empleado para general la boleta: ")
    if codigo not in empleados:
        print("El código ingresado no existe")
        return
    empleado = empleados[codigo]
    sueldo_neto, descuento = calcular_sueldo(empleado)
    #crear el contenido de la boleta
    boleta_texto = f"""
    -------------------
      BOLETA DE PAGO
    -------------------
    Código: {codigo}
    Nombre: {empleado['nombre']}
    Salario Base: ${empleado ['salario_base']:.2f}
    Bonificación: ${empleado ['bonificacion']:.2f}
    Descuento (12%): ${descuento:.2f}
    -------------------
    Sueldo Neto: ${sueldo_neto:.2f}
    -------------------
    """
    #Guardar en un archivo.txt
    with open(f"boleta_{codigo}.txt", "w") as archivo:
        archivo.write(boleta_texto)
    print("Boleta generada correctamente: boleta_{codigo}.txt")
#menu principal
while True:
    print("\nMenu de Gestión de Boletas")
    print("1. Agregar empleado")
    print("2. Generar Boleta")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")
    
    if opcion == "1":
        agregar_empleados()
    if opcion == "2":
        generar_boleta()
    if opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida o ya realizada, intente de nuevo o verifique")