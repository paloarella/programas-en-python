"""
crear un archivo en formato csv, con datos provenientes de una lista
sumar los datos numéricos y colocarlos en la última fila del archivo csv
"""
import csv
import gc

gc.collect() ; #garbage collection
#limpia variables y las procesa mejor

#definir el nombre del archivo
nombre_archivo = "Nivel_Intermedio/datos.csv"

#crear los datos de ejemplo
datos = [
    ['Nombre', 'Edad'],
    ['JUAN', '25'],
    ['MARIA', '19'],
    ['PEDRO', '45'],
    ['ARMANDO', '43']
]

#sumar la columna edad
total_edades = sum(int(row[1]) for row in datos [1:])
print(f"La suma total de las edades es: {total_edades}")

#especificar la fila en la que se colocará el total
fila_total = len(datos) -1

#calcular el promedio de edades
promedio_edades = total_edades / fila_total

#añadir el total a la última fila de datos
datos.append(['TOTAL', total_edades])
datos.append(['PROMEDIO', promedio_edades])
print(datos)

#escribir datos en el archivo
with open(nombre_archivo, 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(datos)

#mostrar los datos escritos en el archivo
with open(nombre_archivo, 'r') as file:
    reader=csv.reader(file)
    for row in reader:
        print(row)

