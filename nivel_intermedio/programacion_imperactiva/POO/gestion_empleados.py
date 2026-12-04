#definimos la clase base Empleados
class Empleado:
    def __init__(self, nombre, puesto, salario):
        self.nombre = nombre
        self.puesto = puesto
        self.salario = salario
    def mostrar_info(self):
        return f"Nombre: {self.nombre}\nPuesto {self.puesto}\nSalario ${self.salario}"
    def tipo_empleado(self):
        return "Empleado regular"
#definir subclase gerente que herede de Empleado
class Gerente(Empleado):
    def __init__(self, nombre, salario, bonus):
        super().__init__(nombre, "Gerente", salario)
        self.bonus = bonus
    def mostrar_info(self):
        info = super().mostrar_info()
        return f"{info}\nBonus: ${self.bonus}"
    def tipo_empleado(self):
        return "Gerente"
#definir una función que reciba una lista de empleados y muestre su información
def mostrar_informacion_empleados(empleados):
    for empleado in empleados:
        print(empleado.mostrar_info())
        print(f"Tipo de empleado: {empleado.tipo_empleado()}")
        print('-'*30) #generar 30 líneas

#crear algunos empleados y gerentes
empleado1 = Empleado("Ana Pérez", "Developer", 7000)
empleado2 = Empleado("Luis Martínez", "Diseñador Gráfico", 6000)
empleado3 = Gerente("Martha Gómez", 9000, 1500)
#crear una lista de empleados que incluya tanto empleados como gerentes
lista_empleados = [empleado1, empleado2, empleado3]
#mostrar informacion de todos los empleados en la lista
mostrar_informacion_empleados(lista_empleados)
