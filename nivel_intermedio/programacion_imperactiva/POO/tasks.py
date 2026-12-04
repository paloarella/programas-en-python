class Task:
    def __init__(self, title, description = ""):
        self.title = title
        self.description = description
        self.completed = False
    def mark_as_completed(self):
        self.completed = True
    def __str__(self):
        status = "✅" if self.completed else "✖️"
        return f"{status} {self.title} - {self.description}"
class TaskManager:
    def __init__(self):
        self.tasks = []
    def add_tasks(self, title, description=""):
        task=Task(title, description)
        self.tasks.append(task) #añadiendo a la lista vacía
        print(f"Tarea '{title}' Agregada correctamente")
    def list_task(self):
        if not self.tasks:
            print("No hay tareas en la lista")
            return
        print(f"\nLista de Tareas:")
        for index, tasks in enumerate(self.tasks, start=1):
            print(f"{index}.{tasks}")
    def mark_task_complete(self, index):
        try:
            task = self.tasks[index-1]
            if task.completed:
                print(f"La tarea '{task.title}' ya está completada")
            else:
                task.mark_as_completed()
                print(f"Tarea '{task.title}' marcada como completada")
        except IndexError as e:
            print("Error: {e}. Intenta de nuevo")
    def delete_task(self, index):
        try:
            task = self.tasks.pop(index-1)
            print(f"Tarea '{task.title}' Eliminada correctamente")
        except IndexError:
            print("Indice de tarea no válido. Intente de nuevo")
    def start(self):
        while True:
            print("\nGestor de Tareas")
            print("1. Agregar tarea")
            print("2. Listar tareas")
            print("3. Marcar tarea como completada")
            print("4. Eliminar tarea")
            print("5. Salir")
            
            choice = input("Seleccione una opción: ").strip() #strip para eliminar los posibles espacios
            if choice == "1":
                title = input("Titulo de la tarea: ").strip()
                description = input("Descripcion de la tarea(opcional) ").strip()
                self.add_tasks(title, description)
            elif choice == "2":
                self.list_task()
            elif choice == "3":
                try:
                    index = int(input("Indice de la tarea a marcar como completada").strip())
                    self.mark_task_complete(index)
                except ValueError as e: 
                    print(f"Error {e}. Ingrese un número válido")
            elif choice == "4":
                try:
                    index = int(input("Índice de la tarea a eliminar: ").strip())
                    self.delete_task(index)
                except ValueError:
                    print("Por favor ingrese un número válido")
            elif choice == "5":
                print("Saliendo del gestor de tareas...")
                break
            else:
                print("Opción no válida, inténtelo de nuevo")   

if __name__ == "__main__":
    task_manager = TaskManager()
    task_manager.start()

