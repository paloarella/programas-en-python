"""
Leer archivo
"""
import csv

def extraer_csv():
    contador = 0

    with open("productos.csv") as archivo_csv:
        lector_csv = csv.reader(archivo_csv)
        #iterar sobre las filas del archivo
        for fila in lector_csv:
            if contador > 0:
                print(fila)
            contador += 1
        print(f"Num iteraciones: {contador}")
extraer_csv()

def extraer_txt():
    with open("informacion.txt") as file:
        contenido = file.read()
        print(contenido)
extraer_txt()

"""
Escribir/leer archivo
"""
def generar_archivo():
    try:
        data_to_write = [['Codigo', 'Producto', 'Stock'], 
                         ['A100', 'XYZ', '200'],
                         ['A200', 'MNO', '210'],
                         ['A300', 'POR', '170']
                         ]
        with open("nuevosdatos.csv", "w", newline = '') as file:
            writer = csv.writer(file)
            writer.writerows(data_to_write)
    except Exception as err:
        print(f"El archivo no se generó {err}")
    else:
        print("Enhorabuena, se generó el archivo")
    finally:
        file.close()
generar_archivo()