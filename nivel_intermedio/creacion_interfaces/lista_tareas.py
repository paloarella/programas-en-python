import tkinter as tk
from tkinter import messagebox

def agregar_tarea(entrada, lista):
    tarea = entrada.get()
    if tarea:
        lista.insert(tk.END, tarea) #guarda la tarea en la lista
        entrada.delete(0, tk.END) #una vez guardada la tarea, se borra de pantalla

def eliminar_tarea(lista):  
    tarea_seleccionada = lista.curselection() #guarda el item seleccionado
    if tarea_seleccionada:
        lista.delete(tarea_seleccionada)

def salir(ventana):
    if messagebox.askokcancel("Salir, ¿Estás segur@?"):
        ventana.destroy()
    
def principal():
    ventana=tk.Tk() #objeto de tipo ventana
    ventana.title("Lista de tareas")
    
    #creando los widgets
    marco_lista = tk.Frame(ventana)
    marco_lista.pack(pady=10)
    
    #listbox
    lista_tareas = tk.Listbox(marco_lista, width=50, height=10)
    lista_tareas.pack(side=tk.LEFT, fill=tk.BOTH) #para el scroll
    
    scrollbar = tk.Scrollbar(marco_lista, orient=tk.VERTICAL)
    scrollbar.config(command=lista_tareas.yview) #permite el scroll vertical
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y) #barra de desplazamiento en lado derecho
    lista_tareas.config(yscrollcommand=scrollbar.set)
    
    marco_entrada = tk.Frame(ventana)
    marco_entrada.pack(pady=5)
    
    etiqueta_tarea = tk.Label(text="Ingrese una nueva tarea")
    etiqueta_tarea.pack(side=tk.LEFT)
    entrada_tarea = tk.Entry(marco_entrada, width=40)
    entrada_tarea.pack(side=tk.LEFT)
    
    boton_agregar=tk.Button(ventana, text="Agregar tarea", command=lambda:agregar_tarea(entrada_tarea, lista_tareas))
    boton_agregar.pack(pady=5)
    
    boton_eliminar = tk.Button(ventana, text="Eliminar tarea", command=lambda:eliminar_tarea(lista_tareas))
    boton_eliminar.pack(pady=5)
    
    boton_cerrar = tk.Button(ventana, text="Salir", command=lambda:salir(ventana))
    boton_cerrar.pack(pady=5)
    ventana.mainloop()
    
if __name__ == "__main__":
    principal()
    

