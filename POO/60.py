class MaquinaCafe:
    def __init__(self):
        self.juan = 100
        self.daza = 100
        self.pablo = 100
    
    def hacer_cafe(self):
        if self.juan >= 10 and self.daza >= 30:
            self.juan -= 10
            self.daza -= 30
            return f"Café listo. Café:{self.juan}g Agua:{self.daza}ml"
        return "Ingredientes insuficientes"
    
    def hacer_capuchino(self):
        if self.juan >= 10 and self.daza >= 30 and self.pablo >= 20:
            self.juan -= 10
            self.daza -= 30
            self.pablo -= 20
            return f"Capuchino listo. Café:{self.juan}g Agua:{self.daza}ml Leche:{self.pablo}ml"
        return "Ingredientes insuficientes"
    
    def rellenar(self):
        self.juan = 100
        self.daza = 100
        self.pablo = 100
        return "Máquina rellenada"

maquina = MaquinaCafe()
print(maquina.hacer_cafe())
print(maquina.hacer_capuchino())
print(maquina.rellenar())