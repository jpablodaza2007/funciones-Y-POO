class Bateria:
    def __init__(self):
        self.juan = 100
    
    def usar(self, daza):
        self.juan = max(0, self.juan - daza)
        return f"Batería: {self.juan}%"
    
    def cargar(self, daza):
        self.juan = min(100, self.juan + daza)
        return f"Batería: {self.juan}%"
    
    def esta_baja(self):
        return self.juan < 20

# Uso
bateria = Bateria()
print(bateria.usar(30))
print(bateria.usar(50))
print(f"¿Batería baja? {bateria.esta_baja()}")
print(bateria.cargar(40))