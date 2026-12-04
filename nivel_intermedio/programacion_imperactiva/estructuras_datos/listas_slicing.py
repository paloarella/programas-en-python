"""
Sintaxis básica
lista[inicio:fin:paso] paso incrementa entre parámetros

lista[inicio:fin] elementos de índice inicio a fin-1, no toma último valor
lista[inicio:] obtiene los elementos desde el índice inicio hasta el final
lista[:fin] obtiene los primeros fin elementos de la lista (comienza desde la parte final)
lista[::-1] se invierte la lista con un paso negativo
"""
lista = [1, 2, 3, 4, 5, 6, 7]
sublista = lista[2:5] #excluye el último número
print(sublista) 
sublista2 = lista[:4] #imprime hasta el 3 índice, el 4 ya no
print(sublista2) 
sublista3 = lista[4:] #imprime hasta el 3 índice, el 4 ya no
print(sublista3) 
sublista4 = lista[-4:-1] #imprime hasta el 3 índice, el 4 ya no
print(sublista4) 

#se puede obtener una copia completa de la lista si no se añaden parámetros
copia_completa = lista[:]
print(copia_completa)

sublista_paso = lista[1:6:2] #toma los índices del 1 al 5, cada 2 elementos (paso)
print(sublista_paso)
