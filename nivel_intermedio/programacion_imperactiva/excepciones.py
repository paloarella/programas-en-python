"""
sintaxis
- try: se coloca el código que podría generar una excepción
- except: se maneja la excepción si ocurre
- else (opcional): se ejecuta si no se lanza ninguna excepción en el bloque try
- finally: se ejecuta siempre, ocurra o no una excepción
"""
def ejemplo_exception001():
    try:
        numero_ingresado = int(input(f"Ingrese el valor del número:"))
        resultado_cal = numero_ingresado / 0
    except Exception as e:
        print(f"Ocurrió la siguiente excepción: {e}")
    else:
        print("No ocurrió ninguna excepción")
    finally:
        print("Terminó la ejecución")
ejemplo_exception001()

"""
Los errores se dividen en 2 categorías:
- error de sintaxis: reglas sintácticas del lenguaje
    estado=False
    if estado == True print("Listo")
- error de excepciones: 
"""
def ejemplo_exception002():
    lista_numeros1 = [1, 2, 3, 4, 5, 6]
    lista_numeros2 = [1, "python", 3, True, 5]
    try:
        indice_ingresado = int(input("Ingrese el índice: "))
        elemento_a_buscar = lista_numeros1[indice_ingresado]
        print(f"El valor mostrado es {elemento_a_buscar}")
    except IndexError:
        print("No se encontró el índice en la lista")
ejemplo_exception002()
 
def ejemplo_exception003():   
    try:
        x= int(input("Introduce un número: "))
        y = 10 / x
        print(f"Resultado {y}")
    except ZeroDivisionError:
        print("Error. No se puede dividir entre cero")
    except ValueError:
        print("Debes introducir números enteros")
ejemplo_exception003()