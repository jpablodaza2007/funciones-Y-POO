class SalaCine:
    def __init__(self, juan, daza):
        self.juan = juan
        self.daza = daza
        self.pablo = daza
    
    def vender_boleto(self):
        if self.pablo > 0:
            self.pablo -= 1
            return f"Boleto vendido. Disponibles: {self.pablo}"
        return "Sala llena"
    
    def asientos_disponibles(self):
        return self.pablo

sala = SalaCine(1, 100)
print(sala.vender_boleto())
print(sala.vender_boleto())
print(f"Asientos disponibles: {sala.asientos_disponibles()}")