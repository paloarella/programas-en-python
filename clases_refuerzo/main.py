"""
importando el modulo, se importa todo en general
"""
import mi_modulo
resultado = mi_modulo.suma(5, 3) #se importa la función/operación de suma de mi_modulo
print(resultado)
print(mi_modulo.mensaje)

"""
importamos únicamente la(s) función(es) deseada(s), solamente lo necesario
"""
from mi_modulo import suma, mensaje
print(suma(10, 5))
print(mensaje)

#as para acortar nombre de archivo
import mi_modulo as m
print(m.resta(8, 3))

"""
crear módulos desde carpetas = paquetes, para que esto pueda suceder, debe de crearse el archivo __init__.py
#__init__ indica que es un paquete
"""
from paquetes.operaciones import multiplicar
print(multiplicar(8, 5))

from paquetes.operaciones import * #importa todas las funciones, pero no es recomendable

