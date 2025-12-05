class TarjetaCredito:
    def __init__(self, juan, daza):
        self.juan = juan
        self.daza = daza
        self.pablo = 0
    
    def comprar(self, alcazar):
        if self.pablo + alcazar <= self.daza:
            self.pablo += alcazar
            return f"Compra aprobada. Saldo usado: ${self.pablo}"
        return "Límite de crédito excedido"
    
    def pagar(self, alcazar):
        self.pablo = max(0, self.pablo - alcazar)
        return f"Pago recibido. Saldo pendiente: ${self.pablo}"
    
    def credito_disponible(self):
        return self.daza - self.pablo

tarjeta = TarjetaCredito("1234-5678", 5000)
print(tarjeta.comprar(1000))
print(tarjeta.comprar(2000))
print(f"Disponible: ${tarjeta.credito_disponible()}")
print(tarjeta.pagar(500))