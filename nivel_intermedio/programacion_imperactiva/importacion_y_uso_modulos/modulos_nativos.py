#varios módulos, características inherentes de ellos -> documentacion en pag oficial python 
# módulo matemático
import math
print(math.pi)
print(math.sqrt(5))

#modulo estadistico
import statistics
datos = [2.9, 10.5, 14, 7, 23.7, 10.5]
media_aritmetica = statistics.mean(datos)
valor_medio = statistics.median(datos)
moda = statistics.mode(datos)
print(media_aritmetica)
print(valor_medio)
print(moda)

#modulo random
import random
numero_azar = random.randint(0, 100)
cursos = ["Python", "Django", "Flask"]
estudiar_mes = random.choices(cursos)
print(numero_azar)
print(estudiar_mes)

#modulo fecha
from datetime import datetime, timedelta
fecha_actual = datetime.now()
print(fecha_actual)
print("Año", fecha_actual.year)
print("Mes", fecha_actual.month)
print("Dia", fecha_actual.day)
print("Hora", fecha_actual.hour)
print("Minutos", fecha_actual.minute)
print("Segundos", fecha_actual.second)

nueva_fecha = fecha_actual + timedelta(days = 7)
print(nueva_fecha)

cadena_fecha = "2023-08-25" #string que representa una fecha
#strptime -> string parse time -> cadena en objeto datetime
fecha_desde_cadena = datetime.strptime(cadena_fecha, "%Y-%m-%d")
print(fecha_desde_cadena)

fecha1 = datetime(2022, 5, 10)
fecha2 = datetime(2022, 3, 15)
#diferencia entre ambas fechas
diferencia_fechas = fecha1 - fecha2
print(f"Diferencia de fechas: {diferencia_fechas}")
