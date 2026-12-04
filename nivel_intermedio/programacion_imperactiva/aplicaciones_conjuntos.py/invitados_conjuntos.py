#conjunto de todos los invitados
invitados = {'Ana', 'Luis', 'Martha', 'Pedro', 'Sofia', 'Jorge'}

#conjunto de invitados que han confirmado su asistencia
confirmaciones = {'Ana', 'Luis', 'Pedro'}

for invitado in confirmaciones:
    print(invitado)

#invitados que han confirmado Forma 1
if 'Ana' in confirmaciones:
    print("Confirma")
else:
    print("No confirma")

#Forma 2
invitadx = input("Ingrese el nombre del invitado: ")
if invitadx in confirmaciones:
    print("Confirma")
else:
    print("No confirma")

#invitados que no han confirmado
no_confirmados = invitados - confirmaciones
print(f"Invitados que no han confirmado su asistencia: {no_confirmados}") #Forma 1

#lista de todos los invitados
todos_invitados = invitados | confirmaciones
print("Lista total de invitados: ", todos_invitados) #forma 2

#métodos
conjunto = {1, 2, 3}
copia = conjunto.copy()
print(copia)

conjunto1 = {1, 2}
conjunto2 = {1, 2, 3}
print(conjunto1.issubset(conjunto2)) #devuelve True o False si conjunto 1 tiene elementos en común con el conjunto 2

conjunto1 = {1, 2}
conjunto2 = {4, 5, 6}
print(conjunto1.isdisjoint(conjunto2)) #devuelve True o False si conjunto 1 no tiene elementos en común con el conjunto 2






