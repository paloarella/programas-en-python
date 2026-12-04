"""
2 almacenes
Realizar operaciones:
- Encontrar productos comunes
- Encontrar productos exclusivos de cada almacén
- Lista completa de todos los productos disponibles en ambos almacénes
"""

almacen1 = {"laptop", "mouse", "teclado", "monitor", "impresora"}
almacen2 = {"teclado", "monitor", "tablet", "smartphone", "impresora"}

#productos comunes
comunes = almacen1.intersection(almacen2)
print(f"Los productos comunes en ambos almacenes son: {comunes}")

#productos exclusivos
exclusivos_almacen1 = almacen1.difference(almacen2)
exclusivos_almacen2 = almacen2.difference(almacen1)
exclusivos = exclusivos_almacen1, exclusivos_almacen2
print(f"Los productos exclusivos de cada almacen son: {exclusivos}")

#lista completa
completa = almacen1.union(almacen2)
print(f"Los productos en ambos almacenes son: {completa}")
