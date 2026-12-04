nombre_curso="python"

nueva_cadena=nombre_curso.upper() #Convertir a mayusculas
nueva_cadena_min=nueva_cadena.lower() #Convertir a minusculas

#print(nueva_cadena)
#print(nueva_cadena_min)

mensaje=" hola mundo "
nuevo_cadena_sin=mensaje.strip() #sin espacios extra
#print(nuevo_cadena_sin)

mensaje_bien="hola mundo desde Python"
#cadena_buscar=mensaje_bien.find("Python") # num ubi caracter # -1 si no lo encuentra
cadena_buscar=mensaje_bien.index("Python") # Valueerror si no lo encuentra
#print(cadena_buscar)

mensaje_bien="hola mundo desde Python"
cadena_reemplazar=mensaje_bien.replace("Python", "Django") # reemplaza valor de la cadena
#print(cadena_reemplazar)

palabras=["manzana","banana","cereza"] # une varias cadenas en una sola cadena
resultado=', '.join(palabras)
print(resultado)
