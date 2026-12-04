from aplicacion_ventas.gestor_de_ventas import Gestor_de_Ventas

def main():
    precio_base=100.0
    porcentaje_impuesto=0.05
    descuento_porcentaje=0.1
    
    gestor=Gestor_de_Ventas(precio_base, porcentaje_impuesto, descuento_porcentaje)
    precio_final=gestor.calcular_precio_final()
    
    print(f"Precio Base: {precio_base}")
    print(f"Impuesto: {porcentaje_impuesto * 100} %")
    print(f"Descuento: {descuento_porcentaje * 100} %")
    print(f"El precio final es: {precio_final}")

if __name__=="__main__":
    main()    
