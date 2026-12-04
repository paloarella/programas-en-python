import tkinter as tk #librerías
from tkinter import messagebox #para crear mensajes personalizados

class SumadorApp:
    def __init__(self, master):
        self.master = master #atributo para definir ventana
        master.title("Sumador")
        self.label1 = tk.Label(master, text = "Numero 1") #para crear el elemento y de qué tipo
        self.label1.grid(row=0, column=0) #para posicionar el elemento
        self.entry1 = tk.Entry(master)
        self.entry1.grid(row=0, column=1)
        self.label2 = tk.Label(master, text = "Numero 2")
        self.label2.grid(row=1, column=0)
        self.entry2 = tk.Entry(master)
        self.entry2.grid(row=1, column=1)
        self.result_label = tk.Label(master, text="")
        self.result_label.grid(row=2, columnspan=2)
        self.sumar_boton =tk.Button(master, text="Sumar", command=self.sumar) #command es para activar un evento
        self.sumar_boton.grid(row=3, columnspan=2)
        self.boton_salir = tk.Button(master, text = "Salir", command=self.salir)
        self.boton_salir.grid(row=4, columnspan=2)
    def sumar(self):
        num1 = float(self.entry1.get())
        num2 = float(self.entry2.get())
        resultado = num1 + num2
        self.result_label.config(text=f"La suma es {resultado}")
    def salir(self):
        if messagebox.askokcancel("Salir", "¿Estás seguro de salir?"):
            self.master.destroy()

#crear un objeto de tipo interfaz en tkinter
if __name__ == "__main__":
    root = tk.Tk() #objeto de tipo master/tkinter
    app = SumadorApp(root) 
    root.mainloop()

