"""
valor_si_verdadero if condicion else valor_si_falso
"""

edad = 18
mensaje = "Eres adulto" if edad >=18 else "Eres menor de edad"
print(mensaje)

numero = 7
par_impar = "Numero par" if numero % 2 == 0 else "Numero impar"
print(par_impar)

nota = 85
resultado = "Excelente nota" if nota >=90 else "Buena nota" if nota >=70 else "Necesita mejorar"
print(resultado)

"""
Uso match
"""
status = input("Ingrese el código status: ")
if status == "200":
    print("Solicitud exitosa")
elif status == "404":
    print("El recurso no fue encontrado")
elif status == "500":
    print("Error interno en el servidor")
else:
    print("El código no existe")
    
status = int(input("Ingrese el código status: "))
match status:
    case 200:
        print("Solicitud exitosa")
    case 404 | 403 | 402:
        print("El recurso no fue encontrado")
    case 500:
        print("Error interno en el servidor")
    case _:    
        print("El código no existe")
        