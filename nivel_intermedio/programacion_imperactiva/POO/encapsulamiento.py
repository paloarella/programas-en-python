class CuentaBancaria:
    def __init__(self, titular, saldo_inicial):
        self.titular = titular 
        self.__saldo = saldo_inicial #saldo definido como privado con __ 2 guiones bajos
    def depositar(self,monto):
        if monto > 0:
            self.__saldo += monto #se accede a saldo y lo modifica (atributo privado/encapsulado)
            print(f"Depósito exitoso. Nuevo Saldo: ${self.__saldo:.2f}")
        else:
            print("El monto a depositar debe ser positivo")
    def retirar(self, monto):
        if 0 < monto < self.__saldo: #que el saldo sea positivo y que haya suficiente saldo
            self.__saldo -= monto
            print(f"Retiro exitoso. Nuevo saldo ${self.__saldo:.2f}")
        else:
            print("Monto inválido o saldo insuficiente")
    def consultar_saldo(self):
        return f"Saldo actual : $ {self.__saldo:.2f}"

#crear una cuenta bancaria/objeto
cuenta = CuentaBancaria("Armando Ruiz", 10000)
#intentar modificar el saldo directamente / no debería funcionar
try:
    cuenta.__saldo = 5000
except AttributeError as e:
    print(f"Error: {e}")

print(cuenta.consultar_saldo())
print(cuenta.depositar(200))
print(cuenta.consultar_saldo())
print(cuenta.retirar(150))
print(cuenta.consultar_saldo()) 