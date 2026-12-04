def mensaje_bienvenida(user, passw, nom = None):
    if user == "Admin" and passw == "123":
        return f"Bienvenido {nom}"
    else:
        return f"Usuario {nom} no válido"

def calcular_edad(nac):
    actual = int(input("Ingrese el año actual: "))
    edad = actual - nac
    return f"Tu edad actual es: {edad}"

def contar_vocales(frase):
    frase = frase.lower()
    vocales = "aeiou"
    contador = 0
    for letra in frase:
        if letra in vocales: 
            contador += 1
    return f"Total de vocales en la palabra: {contador}"

#variable global
mi_variable = "Hola desde mi_modulo"

#clase POO
class Mi_Clase:
    def __init__(self, nombre): #atributos
        self.nombre = nombre
    def saludar(self): #métodos
        return f"Hola, mi nombre es {self.nombre}"

persona = Mi_Clase(nombre = "Paloma")
print(persona.saludar())
