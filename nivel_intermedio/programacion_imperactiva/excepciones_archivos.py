#clic derecho en el archivo a abrir para ver su ruta absoluta en el explorador de archivos
import os #para trabajar con los archivos del sistema
def leer_archivo_ruta_absoluta():
    """ Especificar ubicación completa del archivo desde la raíz del sistema
    Ruta exacta y conocida """
    try:
        archivo = open("C:/programas en python/ejemplo.txt", "r")
        contenido = archivo.read()
        print(contenido)
    except FileNotFoundError:
        print("Error, el archivo no se encontró")
    finally:
        archivo.close()
        print("El archivo se cerró correctamente después de su lectura")

def leer_archivo_ruta_relativa():
    """ Especificar la ubicación del archivo en relación al directorio actual
    Genial para proyectos portables """
    try:
        archivo = open("ejemplo.txt", "r")
        archivo_ruta = "ejemplo.txt"
        ruta_absoluta = os.path.abspath(archivo_ruta)
        contenido = archivo.read()
        print(contenido)
        print(f"La Ruta Absoluta {ruta_absoluta}")
    except FileNotFoundError:
        print("Error, el archivo no se encontró")
    finally:
        archivo.close()
        print("El archivo se cerró correctamente después de su lectura")

def leer_archivo_width_open(): #ayuda a optimizar al máximo los recursos, ya que no debe de cerrarse con close, y no genera errores inecesarios. el archivo se cierra automáticamente
    try:
        with open('ejemplo.txt') as archivo:
            contenido=archivo.read()
            print(contenido)
    except FileNotFoundError:
        print("Error, el Archivo no se encontró")

leer_archivo_ruta_absoluta()      
leer_archivo_ruta_relativa() 
leer_archivo_width_open() 