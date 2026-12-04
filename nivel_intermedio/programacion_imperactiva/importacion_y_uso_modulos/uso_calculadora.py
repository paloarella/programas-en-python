#archivo uso_calculadora.py debe estar fuera de la carpeta
from calculadora.suma import sumar
from calculadora.resta import restar
from calculadora.multiplicacion import multiplicar
from calculadora.division import dividir

def main():
    a = 10
    b = 5
    print(f"La suma de {a} + {b} = {sumar(a, b)}")
    print(f"La resta de {a} - {b} = {restar(a, b)}")
    print(f"La multiplicacion de {a} * {b} = {multiplicar(a, b)}")
    print(f"La division de {a} / {b} = {dividir(a, b)}")

if __name__ == "__main__": #convención en python que se utiliza para permitir un archivo de tipo script
#pueda funcionar como un programa de manera independiente o como un módulo importable en otros scripts
    main()
