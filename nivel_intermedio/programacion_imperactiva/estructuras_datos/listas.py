valores = []
valores = list()

valores = [1200, 1900, 1700, "Juan", True, [1201, 99]]
frutas = ["manzana", "cereza", "pera", "banana"]

print(valores[0]) #Índice inicial, derecha a izquierda
print(valores[-1]) #Índice final, izquierda a derecha

valores.append("Yop")
valores.insert(2, "María")
valores.pop(3)
valores.remove("María")
valores[2]=1900
cant_elem = len(valores)
cant_1900 = valores.count(1900)

frutas.sort()

print(valores)
print(f"La lista tiene: {cant_elem} elementos")
print(f"La lista ordenada alfabéticamente es: {frutas}")
print(f"El valor de 1900 se repite: {cant_1900} veces")

frutas.reverse()
print(f"La lista ordenada alfabéticamente al revés es: {frutas}")

for fruta in frutas:
    print(fruta)