class Product:
    def __init__(self, name, quantity, price):
        self.name = name
        self.quantity = quantity
        self.price = price
    def update_quantity(self, quantity):
        self.quantity = quantity
    def update_price(self, price):
        self.price = price
    def __str__(self):
        return f"Producto: {self.name}, Cantidad: {self.quantity}, Precio: ${self.price:.2f}"
class InventoryManager:
    def __init__(self):
        self.inventory = {} #usar un diccionario para almancenar productos por nombre
    def add_product(self, name, quantity, price):
        if name in self.inventory:
            print(f"El producto '{name}' ya se encuentra en el inventario. Actualizando la cantidad y el precio")
            self.inventory[name].update_quantity(quantity)
            self.inventory[name].update_price(price)
        else:
            self.inventory[name]=Product(name, quantity, price)
            print(f"Producto '{name}' agregado al inventario")
    def list_product(self):
        if not self.inventory:
            print("El inventario está vacío")
            return
        print("\nLista de productos del inventario: ")
        for product in self.inventory.values():
            print(product)
    def search_product(self, name):
        if name in self.inventory:
            print(self.inventory[name])
        else:
            print(f"El producto '{name}' no se encontró en el inventario")
    def update_product(self, name, quantity=None, price=None):
        if name in self.inventory:
            if quantity is not None:
                self.inventory[name].update_quantity(quantity)
                print(f"Cantidad del producto '{name}' actualizada a {quantity}")
            if price is not None:
                self.inventory[name].update_price(price)
                print(f"Precio del producto '{name}' actualizado a {price}")
        else:
            print(f"El producto '{name}' no existe en el inventario")
    def delete_product(self, name):
        if name in self.inventory:
            del self.inventory[name] #nombre es la clave
            print(f"Producto '{name}' eliminado del inventario")
        else:
            print(f"El producto '{name}' no existe en el inventario")
    def start(self):
        while True:
            print("\nGestor de Inventario")
            print("1. Agregar Productos")
            print("2. Listar Productos")
            print("3. Buscar Productos")
            print("4. Actualizar Producto")
            print("5. Eliminar Producto")
            print("6. Salir")
            choice = input("Ingrese una opción: ").strip()
            if choice == "1":
                name = input("Ingrese el nombre del producto: ").strip()
                try:
                    quantity = int(input("Cantidad del Producto:").strip())
                    price = float(input("Precio del Producto: ").strip())
                    self.add_product(name, quantity, price)
                except ValueError:
                    print("Por favor ingrese una cantidad y un precio válido")
            elif choice == "2":
                self.list_product()
            elif choice == "3":
                name = input("Ingrese el nombre del producto a buscar: ").strip()
                self.search_product(name)
            elif choice == "4":
                name = input("Ingrese el nombre del producto a actualizar: ").strip()
                try:
                    quantity = input("Nueva cantidad (dejar en blanco para no cambiar): ")
                    price = input("Nuevo precio (dejar en blanco para no cambiar): ")
                    quantity = int(quantity) if quantity else None #si se deja en blanco, no pasa nada, pero si se llena, se actualizará
                    price = int(price) if price else None
                    self.update_product(name, quantity, price)
                except ValueError:
                    print("Por favor ingrese valores numéricos para cantidad y precio")
            elif choice == "5":
                    name = input("Ingrese el nombre del producto a eliminar: ").strip()
                    self.delete_product(name)
            elif choice == "6":
                print("Saliendo del programa")
                break
            else:
                print("Opción no válida, intente de nuevo")

if __name__ == "__main__":
    inventory_manager = InventoryManager()
    inventory_manager.start()