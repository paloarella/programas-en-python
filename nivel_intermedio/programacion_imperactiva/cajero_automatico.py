saldo_cajero = 1000

def consultar_saldo():
    print(f"Tu saldo actual es: ${saldo_cajero}")
consultar_saldo()

def retirar_saldo():
    global saldo_cajero
    cantidad = float(input("Ingrese la cantidad a retirar: $"))
    if cantidad > saldo_cajero:
        print("No hay suficiente saldo")
    else:
        saldo_cajero -= cantidad
        print(f"Haz retirado: ${cantidad}\nSaldo actual: ${saldo_cajero}")
retirar_saldo()

def depositar():
    global saldo_cajero
    cantidad = float(input("Ingrese la cantidad a depositar: $"))
    saldo_cajero += cantidad
    print(f"Haz depositado: ${cantidad}\nSaldo actual: ${saldo_cajero}")
depositar()

#menu
def mostrar_menu():
    print("\nMenu de opciones: ")
    print("1. Consultar saldo")
    print("2. Retirar saldo")
    print("3. Depositar")
    print("4. Salir")
    
while True:
    mostrar_menu()
    opcion = int(input("Ingrese la opcion a elegir: "))
    if opcion == 1:
        consultar_saldo()
    elif opcion == 2:
        retirar_saldo()
    elif opcion == 3:
        depositar()
    elif opcion == 4:
        print("Saliendo del programa...")
        break
    else:
        print("Opcion no valida, intenta nuevamente")

