class TanqueCombustible:
    def __init__(self, juan):
        self.juan = juan
        self.daza = 0
    
    def llenar(self, pablo):
        if self.daza + pablo <= self.juan:
            self.daza += pablo
            return f"Tanque llenado. Nivel: {self.daza}L"
        return "Excede capacidad"
    
    def usar(self, pablo):
        if self.daza >= pablo:
            self.daza -= pablo
            return f"Combustible usado. Quedan: {self.daza}L"
        return "Combustible insuficiente"
    
    def porcentaje(self):
        return (self.daza / self.juan) * 100

tanque = TanqueCombustible(50)
print(tanque.llenar(30))
print(f"Nivel: {tanque.porcentaje():.1f}%")
print(tanque.usar(10))