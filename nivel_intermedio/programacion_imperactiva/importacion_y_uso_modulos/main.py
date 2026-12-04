"""
Programacion Modular. Forma1. Muy buena práctica
"""
from utilidades import mensaje_bienvenida, calcular_edad, contar_vocales

print(mensaje_bienvenida("Admin", "1234", "Armando"))
print(calcular_edad(2005))
print(contar_vocales("Muercielago"))


"""
Forma2
"""
import utilidades #as util, y sustituirlo dentro de las variables de utilidades como util (acortar código)


#acceder a la variable del modulo
print(utilidades.mi_variable)
print(utilidades.mensaje_bienvenida("Admin", "1234", "Armando"))
objeto = utilidades.Mi_Clase("Paloma")
print(objeto.saludar())


from utilidades import * #importa todos los datos de utilidades, no muy recomendable