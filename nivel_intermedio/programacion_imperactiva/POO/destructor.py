class Archivo:
    def __init__(self, nombre_archivo):
        self.nombre_archivo = nombre_archivo
        self.archivo = open(nombre_archivo, "w")
        print(f"Archivo '{self.nombre_archivo}' Abierto")
    def escribir(self, contenido):
        self.archivo.write(contenido)
    def __del__(self):
        self.archivo.close() #cierre del archivo
        print(f"Archivo '{self.nombre_archivo}' Cerrado")

#crear y usar el objeto archivo
archivo = Archivo("ejemplo.txt")
archivo.escribir("Hola desde el curso de Python")

#del archivo #llamar al destructor