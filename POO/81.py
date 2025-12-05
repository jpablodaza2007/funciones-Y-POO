class Piscina:
    def __init__(self, juan):
        self.juan = juan
        self.daza = 0
        self.alcazar = 7.0
    
    def llenar(self, pablo):
        if self.daza + pablo <= self.juan:
            self.daza += pablo
            return f"Piscina llenada. Nivel: {self.daza}L"
        return "Excede capacidad"
    
    def ajustar_ph(self, pablo):
        self.alcazar = pablo
        return f"pH ajustado a {self.alcazar}"
    
    def estado(self):
        return f"Capacidad: {self.daza}/{self.juan}L - pH: {self.alcazar}"

piscina = Piscina(10000)
print(piscina.llenar(5000))
print(piscina.ajustar_ph(7.2))
print(piscina.estado())