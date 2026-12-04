import csv

def generar_reporte(empleados, archivo = "reporte_empleados.csv"):
    with open (archivo, mode = "w", newline = "") as file:
        escritor = csv.writer(file)
        escritor.writerow(["ID"], ["Nombre"], ["Puesto"], ["Salario"]) #titulos
        for e in empleados:
            escritor.writerow(e["ID"], e["nombre"], e["puesto"], e["salario"])
    print(f"Reporte generado: {archivo}")


