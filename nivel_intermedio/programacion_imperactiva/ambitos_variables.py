"""
Ambito Global
"""
#variable global
x = 10

def mi_funcion():
    #varible local
    y = 5
    print(f"Dentro de mi funcion x = {x}") #accede a la variable global
    print(f"Dentro de mi funcion y = {y}") #accede a la variable local
mi_funcion()

contador = 0
def incrementar():
    global contador #global indica que usaremos la variable global, si no se indica, se crearía una nueva función global local
    contador += 1
    print(f"Dentro de incrementar, contador = {contador}")
incrementar()

#variable global para llevar el registro de números de usuarios activos
usuarios_activos = 0

def iniciar_sesion(nombre_usuario):
    global usuarios_activos
    usuarios_activos += 1
    print(f"Usuario {nombre_usuario}, ha iniciado sesión")
    print(f"Número de usuarios: {usuarios_activos}")

def cerrar_sesion(nombre_usuario):
    global usuarios_activos
    usuarios_activos += 1
    print(f"Usuario {nombre_usuario}, ha cerrado sesión")
    print(f"Número de usuarios: {usuarios_activos}")

#simulación de usuario iniciando y cerrando sesión
iniciar_sesion("Pamela")
iniciar_sesion("Diego")
cerrar_sesion("Pamela")
cerrar_sesion("Diego")

