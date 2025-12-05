class Huerto:
    def __init__(self, juan):
        self.juan = juan
        self.daza = []
    
    def plantar(self, pablo):
        self.daza.append({"planta": pablo, "dias": 0})
        return f"{pablo} plantado"
    
    def regar(self):
        for planta in self.daza:
            planta["dias"] += 1
        return "Huerto regado"
    
    def cosechar(self, pablo):
        for planta in self.daza:
            if planta["planta"] == pablo and planta["dias"] >= 7:
                self.daza.remove(planta)
                return f"{pablo} cosechado"
        return "No está listo para cosechar"
    
huerto = Huerto("Mi Huerto")
print(huerto.plantar("Tomate"))
print(huerto.plantar("Lechuga"))
for i in range(7):
    huerto.regar()
print(huerto.cosechar("Tomate"))