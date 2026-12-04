import tkinter as tk

def mostrar_mensaje():
    etiqueta.config(text="Botón Presionado")

def mostrar_texto():
    texto = entrada.get() #capturar el texto ingresado dentro del campo entrada
    etiqueta.config(text=f"Texto ingresado: {texto}")

#crear una ventana principal
ventana = tk.Tk()
ventana.title("Ventana Básica")

#establecer el tamaño de la ventana
ventana.geometry("300x200")

#crear un widget de tipo etiqueta
etiqueta = tk.Label(ventana, text="hola mundo desde Tkinter")
etiqueta.pack()

entrada = tk.Entry(ventana) #para crear campos de entrada de texto
entrada.pack()

#crear un botón
boton = tk.Button(ventana, text="Presiona", command=mostrar_texto)
boton.pack()

#iniciar el bucle principal de la aplicación
ventana.mainloop()

