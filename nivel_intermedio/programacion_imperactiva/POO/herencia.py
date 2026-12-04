class Vehiculo:
    def __init__(self, marca, modelo, año):
        self.marca = marca
        self.modelo = modelo
        self.año = año
    def mostrar_información(self):
        return f"{self.marca} {self.modelo} {self.año}"
    
class Coche(Vehiculo): #hereda de Vehiculo
    def __init__(self, marca, modelo, año, numero_puertas):
        super().__init__(marca, modelo, año) #utilizar super para heredar los métodos de la superclase
        self.numero_puertas = numero_puertas
    def mostrar_información(self):
        base_info = super().mostrar_información()
        return f"Información general: {base_info}, puertas {self.numero_puertas}"    

class Moto(Vehiculo): #moto utiliza la clase base Vehiculo
    def __init__(self, marca, modelo, año, tipo_motor):
        super().__init__(marca, modelo, año) #herencia -> esos atributos pertenecen a Vehiculo      
        self.tipo_motor = tipo_motor 

#crear instancias de los vehiculos
mi_coche = Coche("Toyota", "Corola", 2020, 4)
mi_moto = Moto("Harley-Dav", "Iron 883", 2024, "V-Twin")
#mostrar la información
print(mi_coche.mostrar_información())
print(mi_moto.mostrar_información())


        