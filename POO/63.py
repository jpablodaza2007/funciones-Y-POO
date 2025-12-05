class Electrodomestico:
    def __init__(self, juan, daza):
        self.juan = juan
        self.daza = daza
        self.pablo = False
    
    def encender(self):
        self.pablo = True
        return f"{self.juan} encendido"
    
    def apagar(self):
        self.pablo = False
        return f"{self.juan} apagado"
    
    def consumo_por_hora(self):
        return self.daza if self.pablo else 0

lavadora = Electrodomestico("Lavadora", 800)
print(lavadora.encender())
print(f"Consumo: {lavadora.consumo_por_hora()} watts")
print(lavadora.apagar())