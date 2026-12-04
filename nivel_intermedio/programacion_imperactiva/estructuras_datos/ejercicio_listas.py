frutas = list()

#ingresar de manera dinámica valores a la lista
while True:
    nueva_fruta = input("Ingrese la fruta: ")
    if nueva_fruta in frutas:
        posicion = frutas.index(nueva_fruta)
        print(f"La fruta ya existe y se encuentra en la posición {posicion}")
        respuesta = input("¿Desea continuar? (S/N): ").lower()
        if respuesta == "n":
            break
    else:
        frutas.append(nueva_fruta)
        print(frutas)


lista = ["manzana", "banana", "cereza", "naranja"]
for index, nombre in enumerate(frutas, start=1): #enumerate devuelve el índice[comienza en 0] y nombre y lp guarda
    print(f"{index} {nombre}")
