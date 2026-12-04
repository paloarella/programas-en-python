class Task: #clase para ayudar a gestionar tareas por tareas
    def __init__(self, title, description = ""):
        self.title=title
        self.description=description
        self.completed = False
    def mark_completed(self): #saber si tarea está completa o no
        self.completed = True
    def __str__(self):
        status = " ✅ " if self.completed else " ✖️ "
        return f"{status} {self.title} - {self.description}"

tarea1 = Task(title="Aprende POO: ", description="Revisar el capítulo IV de CC")
tarea2 = Task(title="Aprende Tkinter: ", description="Revisar el capítulo V de CC")
tarea3 = Task(title="Aprende BD: ", description="Revisar el capítulo VI de CC")
print(f"{tarea1.title} {tarea1.description}")
print(f"{tarea2.title} {tarea2.description}")
print(f"{tarea3.title} {tarea3.description}")
print(tarea1)

class TaskManager: #administra una lista de tareas
    def __init__(self):
        self.tasks = [] #lista vacía donde se van a almacenar todas las tareas que se van a ingresar
    def add_task(self, title, description=""):
        task = Task(title, description)
        self.tasks.append(task)
    def list_tasks(self):
        print("\n Lista tareas: ")
        if not self.tasks:
            print("No hay tareas que mostrar aún")
            return #salir del método
        else:
            #guarda índice y nombre de la tarea mientras recorre la lista, y empieza desde 1
            for i, task in enumerate(self.tasks, start=1):     
                print(f"{i}.{task}")
    def complete_task(self, index):
        #Se ajusta el índice de 1-base (usuario) a 0-base (lista) restando 1
        zero_based_index = index - 1
        if 0<= zero_based_index < len(self.tasks):
            self.tasks[zero_based_index].mark_completed()
            print(f"Tarea '{self.tasks[zero_based_index].title.strip()}' Completada")
        else:
            print(f"Indice {index} inválido. Debe estar entre 1 y {len(self.tasks)}")

if __name__ == "__main__":       
    manager = TaskManager()
    #agregando algunas tareas
    manager.add_task("Estudiar POO", "Repasar conceptos de clase y objetos")
    manager.add_task("Hacer ejercicio", "Caminar 30 minutos")
    manager.list_tasks()
    print(f"\nCompletando la tarea 2...")
    manager.complete_task(2)
    print("Lista de tareas actualizada> ")
    manager.list_tasks()
   

