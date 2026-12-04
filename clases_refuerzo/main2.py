from empleados.gestion import agregar_empleado, listar_empleados, calcular_nomina
from empleados.reportes import generar_reporte

#agregar empleados
agregar_empleado(1, "Paloma", "Desarrollador", 50000)
agregar_empleado(2, "Elvia", "Analista", 40000)
agregar_empleado(3, "Sarahi", "Gerente", 10000)

#listar empleados
empleados = listar_empleados()
print("\n Lista empleados")
for e in empleados:
    print(f"{e['ID']} - {e['nombre']} ({e['puesto']}) - ${e['salario']: .2f}")

#calcular la nomina
print(f"\nNomina total: ${calcular_nomina():.2f}")

#generar el reporte
generar_reporte(empleados)

