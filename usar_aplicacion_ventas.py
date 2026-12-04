from aplicacion_ventas.gestor_de_ventas import Gestor_de_Ventas

def main():
    precio_base = 100.0
    impuesto_porcentaje = 0.05 #5%
    descuento_porcentaje = 0.10 #10%
    gestor = Gestor_de_Ventas(precio_base, impuesto_porcentaje, descuento_porcentaje)
    precio_final = gestor.calcular_precio_final()
    print(f"Precio base: {precio_base}")
    print(f"Impuesto: {impuesto_porcentaje * 100}%")
    print(f"Descuento: {descuento_porcentaje * 100}%")
    print(f"El precio final es: {precio_final}")

if __name__ == "__main__":
    main()    