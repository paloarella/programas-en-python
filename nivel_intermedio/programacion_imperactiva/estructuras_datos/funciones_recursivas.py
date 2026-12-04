"""
def funcion_recursiva(parametros):
    #caso base: condicion de parada
    if condicion_base:
        return resultado_base
    else:
        #caso recursivo: llamada a la función con parámetros modificados
        return funcion_recursiva(parametros_modificados)
"""

#definicion de recursividad
#caso base : el factorial de 0 es 1
#caso recursivo : n! = n(n-1)!
def factorial(n):
    #caso base
    if n==0:
        return 1
    else:
        #caso recursivo
        return n * factorial(n-1)
print(factorial(5))    

