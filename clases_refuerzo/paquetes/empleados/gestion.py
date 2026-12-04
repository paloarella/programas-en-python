empleados = [] #lista global para almacenar a los empleados

def agregar_empleado(id, nombre, puesto, salario):
    empleado = {
        "ID" : id,
        "nombre" : nombre, 
        "puesto" : puesto, 
        "salario" : salario
    }
    empleados.append(empleado)

def listar_empleados():
    return empleados

def calcular_nomina():
    #iterar todos los empleados de la lista, cada empleado se guarda en la variable e. después de guardar, se suman todos los salarios de todos los empleados
    return sum(e["salario"] for e in empleados) 
    
