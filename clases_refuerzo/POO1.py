class Persona: #crear clase
    def __init__(self, nombre, edad): #atributos
        self.nombre = nombre
        self.edad = edad

    def __str__(self): #cuando tú lo pones en objeto, te devuelve todo lo que está en el contenido
        return f"El nombre de la persona es: {self.nombre} y la edad es {self.edad}"

    def saludar(self):
        print(f"Hola me llamo {self.nombre} y tengo {self.edad} años")

persona1 = Persona("Pedro", 48) #crear objeto     
persona2 = Persona("Luis", 30)
print(persona1.nombre)
print(f"La edad de {persona2.nombre} es de {persona2.edad} años")
persona1.saludar() #como es un método, lleva paréntesis

"""
Cambio dolar
"""
#ventana con tkinter
# - una entrada para pesos, un botón para convertir, un texto para mostrar el valor en dólares
import tkinter as tk
from tkinter import messagebox

class ConvertirDivisas:
    def __init__(self, tipo_cambio):
        self.tipo_cambio = tipo_cambio
    def convertiradolares(self, pesos):
        return round(pesos / self.tipo_cambio, 2)

class AplicacionCambio:
    def __init__(self, root):
        self.root = root
        self.root.title("Conversor de Pesos a Dólares")
        self.root.geometry("350x200")
        self.root.configure(bg="#faf1e0")
        #crear una instancia del conversor
        self.conversor = ConvertirDivisas(tipo_cambio = 21)
        #crear etiquetas y campos
        self.label_pesos = tk.Label(root, text="Ingrese el monto en pesos", bg="#e0f7fa")
        self.label_pesos.pack(pady=10)
        self.entrada_pesos = tk.Entry(root, width = 20, font=("Arial", 14))
        self.entrada_pesos.pack()
        self.boton_convertir=tk.Button(root, text = "Convertir a dólares", command=self.convertir)
        self.boton_convertir.pack(pady=10)
        self.resultado = tk.Label(root, text = "", font=("Arial", 14), bg = "#e0f7fa")
        self.resultado.pack() #para que se muestre en la ventana
    def convertir(self):
        try:
            pesos = float(self.entrada_pesos.get())
            if pesos < 0:
                raise ValueError
            dolares = self.conversor.convertiradolares(pesos)
            self.resultado.config(text=f"Equivalen a: ${dolares} USD")
        except ValueError:
            messagebox.showerror("Error", "Ingrese un número válido mayor o igual a 0")
        
if __name__ == "__main__":
    ventana = tk.Tk()
    app = AplicacionCambio(ventana)
    ventana.mainloop()




       