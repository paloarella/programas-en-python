def mostrar_rep_ventas():
    print("Reporte de ventas del día: ")
    with open('ventas.txt', 'r') as archivo: #r -> read, solo leer el archivo
        contenido = archivo.readlines() #lee todas las líneas 
        if contenido:
            for linea in contenido:
                print(linea.strip()) #añade líneas eliminando saltos de línea extra
            else:
                print("No se encontró archivo")
                
mostrar_rep_ventas()               