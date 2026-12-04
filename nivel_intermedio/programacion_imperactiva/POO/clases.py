#definición de una clase
class Persona: #plantilla/molde
    def __init__(self, nombre, edad): #constructor, init inicializa los conceptos de una clase
        self.nombre = nombre #self permite acceder a los métodos y atributos de la clase
        self.edad = edad
    def saludar(self):
        return f"Hola, mi nombre es {self.nombre} y tengo {self.edad} años"
#creación de un objeto de la clase persona
persona1 = Persona("Armando", 25)
persona2 = Persona("Saris", 18)
print(persona1.nombre)
print(persona1.__dict__) #imprime los atributos en forma de diccionario
print(persona2.edad)
print(persona2.saludar())

"""
Biblioteca
"""
class Autor:
    def __init__(self, name, ageofbirth):
      self.name = name
      self.ageofbirth = ageofbirth
    def __str__(self): #método especial que devuelve una representación e forma de cadena de texto , útil para imprimir, cuando se llame al objeto
        return f"{self.name} (nacido en {self.ageofbirth})"
autor1 = Autor("Gabriel García Márquez", "1927")
print(autor1)

class Libro:
    def __init__(self, titulo, autor, año_publi):
        self.titulo = titulo
        self.autor = autor #debe de ser una instancia de Autor (ya existe)
        self.anio_publi = año_publi
    def __str__(self):
        return f"{self.titulo} por {self.autor} (publicado en {self.anio_publi})"
libro1 = Libro("Yo antes de ti", "Jojo Moyes", "2010")
print(libro1)

class Biblioteca:
    def __init__(self):
        self.libros = []
    def añadir_libros(self, libro):
        self.libros.append(libro)
    def mostrar_libros(self):
        if not self.libros:
            return "La biblioteca está vacía"
        return "\n".join(str(libro) for libro in self.libros)
#crear autor
autor2 = Autor("Isabel Allende", "1942-08-06")
#crear libros
libro2 = Libro("Cien Años de Soledad", autor1, 1967)
libro2 = Libro("La Casa de los Espíritus", autor2, 1982)
#crear biblioteca
mi_biblioteca = Biblioteca()
#añadir libros a la biblioteca
mi_biblioteca.añadir_libros(libro1)
mi_biblioteca.añadir_libros(libro2)

#Mostrar libros en la biblioteca
print(mi_biblioteca.mostrar_libros())
