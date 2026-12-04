"""
01 calcular el precio de un producto con IVA

precio_sin = 100
iva = 0.16
precio_con = precio_sin * (1+iva)
print(f"Precio con IVA: {precio_con:.2f}") #.2f solo muestra 2 núm flot

nombre_prod = input("Ingrese el nombre del producto: ")
precio_prod = float(input ("Ingrese el precio del producto: "))
cant_prod = int(input ("Cuántos productos comprará: "))
total_pagar = precio_prod * cant_prod
iva_apagar = 0.16
total_neto = (total_pagar * iva_apagar) + total_pagar
print (f"La cantidad a pagar es: {total_pagar: .2f}, con IVA es: {total_neto}")
"""

"""
02 calcular el salario semanal

nombre_trabajador = input("Ingrese el nombre del trabajador: ")
horas_trab = float(input("Ingrese las horas trabajadas: "))
tarifa_hora = int(input ("Ingrese la tarifa por hora: "))
salario_diario = horas_trab * tarifa_hora
print(f"El salario diario del trabajador {nombre_trabajador} es: {salario_diario}")
"""

"""
03 promedio notas

nota1 = int(input("Ingresar la nota uno: "))
nota2 = int(input("Ingresar la nota dos: "))
nota3 = int(input("Ingresar la nota tres: "))
prom = (nota1 + nota2 + nota3) / 3
print(f"El promedio obtenido final es: {prom}")
if prom >= 6:
    print(f"Aprobaste")
else:
    print(f"No aprobaste")
    
"""

"""
04 convertir dólares a euros

cant_dolares = int(input("Ingrese la cantidad de dólares a convertir: "))
tipo_cambio = float(input("Ingrese el tipo de cambio actual: "))
total_euros = cant_dolares * tipo_cambio
print(f"La cantidad total de euros es: {total_euros:.2f}")
"""

"""
05 Convertir segundos a horas, minutos y segundos

segundos = int(input("Ingrese el número de segundos: "))
horas = segundos // 3600
minutos = (segundos % 3600) // 60
segundos_restantes = segundos % 60

print(f"Total de horas: {horas}, total de minutos: {minutos}, segundos restantes: {segundos_restantes}")

"""