import tkinter as tk
from tkinter import messagebox

class Task:
    def __init__(self, title, description = ""):
            self.title=title
            self.description=description
            self.completed = False
    def mark_completed(self): #saber si tarea está completa o no
        self.completed = True
    def __str__(self):
        status = " ✅ " if self.completed else " ✖️ "
        return f"{status} {self.title} - {self.description}"

class TaskManager: #administra una lista de tareas
    def __init__(self):
        self.tasks = []
    def add_task(self, title, description=""):
        if title:
            task = Task(title, description)
            self.tasks.append(task)
            return True
        return False
    def complete_task(self, index):
        #Se ajusta el índice de 1-base (usuario) a 0-base (lista) restando 1
        zero_based_index = index - 1
        if 0<= zero_based_index < len(self.tasks):
            self.tasks[zero_based_index].mark_completed()
    def get_tasks(self):
        return self.tasks

class TaskApp: #crear la interface
    def __init__(self, root):
        self.manager = TaskManager() #la ventana utilizará la clase TaskManager para que pueda adicionar/eliminar tareas
        self.root = root #para crear la ventana llamada root
        self.root.title("Gestor de Tareas")
    def create_widgets(self):
        """agregar etiquetas"""
        tk.Label(self.root, text="Titulo").grid(row=0, column=0, sticky="e")
        #título
        self.title_entry = tk.Entry(self.root, width=40)
        #coordenadas
        self.title_entry.grid(rox=0, column=1, padx=5, pady=5)
        tk.Label(self.root, text="Descripcion").grid(row=1, column=0, sticky="e")
        self.desc_entry = tk.Entry(self.root, width=40)
        self.desc_entry.grid(rox=1, column=1, padx=5, pady=5)
        
        """agregar un botón"""
        self.add_button = tk.Button(self.root, text="Agregar Tarea", command=self.add_task)
        self.add_button.grid(row=2, column=0, columnspan=2, pady=10)
        """agregar una lista de tareas"""
        self.task_frame = tk.Frame(self.root)
        self.task_frame.grid(row=3, column=0, columnspan=2)
        
        def add_task(self):
            title= self.title_entry.get()
            description = self.description_entry.get()
            if self.manager.add_task(title, description):
                self.title_entry.delete(0, tk.END)
                self.desc_entry.delete(0, tk.END)
            else:
                messagebox.showwarning("Advertencia. El título es obligatorio")
        
        def update_task_list(self):
            #limpiar tareas anteriores
            for widget in self.task_frame.winfo_children(): #va a limpiar todos los controles
                widget.destroy()
            tasks=self.manager.get_tasks()
            if not tasks:
                tk.Label(self.task_frame, text="No hay tareas en la lista").pack()
                return
            for index, task in enumerate(tasks):
                task_str = str(task)
                task_label = tk.Label(self.task_frame, text=task_str, anchor="w", width=60)
                task_label.grid(row=index, column=0, sticky="w")
                if not task.completed:
                    done_btn=tk.Button(self.task_frame, text="Completar", command=lambda i=index: self.complete_task(i))
                    done_btn.grid(row=index, column=1)
        
        def complete_task(self, index):
            self.manager.complete_task(index)
            self.update_task_list()

