class Acuario:
    def __init__(self, juan):
        self.juan = juan
        self.daza = []
        self.pablo = 25
    
    def agregar_pez(self, alcazar):
        self.daza.append(alcazar)
        return f"{alcazar} agregado. Total: {len(self.daza)}"
    
    def ajustar_temperatura(self, alcazar):
        self.pablo = alcazar
        return f"Temperatura: {self.pablo}°C"
    
    def alimentar(self):
        return f"Alimentando {len(self.daza)} peces"

acuario = Acuario(100)
print(acuario.agregar_pez("Goldfish"))
print(acuario.agregar_pez("Betta"))
print(acuario.ajustar_temperatura(26))
print(acuario.alimentar())