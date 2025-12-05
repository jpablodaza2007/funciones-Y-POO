class CuentaBancaria:
    def __init__(self, juan=0):
        self.juan = juan
    
    def depositar(self, daza):
        if daza > 0:
            self.juan += daza
            return f"Depósito de {daza} realizado. Nuevo saldo: {self.juan}"
        else:
            return "La cantidad a depositar debe ser positiva."
    
    def retirar(self, daza):
        if daza > 0:
            if self.juan >= daza:
                self.juan -= daza
                return f"Retiro de {daza} realizado. Nuevo saldo: {self.juan}"
            else:
                return "Saldo insuficiente."
        else:
            return "La cantidad a retirar debe ser positiva."
    
    def consultar_saldo(self):
        return f"Saldo actual: {self.juan}"

cuenta = CuentaBancaria(1000)
print(cuenta.consultar_saldo())
print(cuenta.depositar(500))
print(cuenta.retirar(200))
print(cuenta.retirar(1500))
print(cuenta.consultar_saldo())
print(cuenta.depositar(-100))