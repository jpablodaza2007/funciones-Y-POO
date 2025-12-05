class CocheraPrivada:
    def __init__(self, juan):
        self.juan = juan
        self.daza = None
        self.pablo = False
    
    def estacionar(self, alcazar):
        if not self.pablo:
            self.daza = alcazar
            self.pablo = True
            return f"Vehículo {alcazar} estacionado"
        return "Cochera ocupada"
    
    def retirar(self):
        if self.pablo:
            alcazar = self.daza
            self.daza = None
            self.pablo = False
            return f"Vehículo {alcazar} retirado"
        return "Cochera vacía"
    
    def estado(self):
        if self.pablo:
            return f"Ocupada por {self.daza}"
        return "Disponible"

cochera = CocheraPrivada("A1")
print(cochera.estacionar("ABC123"))
print(cochera.estado())
print(cochera.retirar())
print(cochera.estado())