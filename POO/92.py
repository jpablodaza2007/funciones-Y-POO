class Clima:
    def __init__(self, juan):
        self.juan = juan
        self.daza = 20
        self.alcazar = 50
    
    def actualizar(self, alcazar, humedad):
        self.daza = alcazar
        self.alcazar = humedad
        return f"{self.juan}: {self.daza}°C, Humedad: {self.alcazar}%"
    
    def esta_caluroso(self):
        return self.daza > 30
    
    def esta_humedo(self):
        return self.alcazar > 70

clima = Clima("Bogotá")
print(clima.actualizar(18, 65))
print(f"¿Caluroso? {clima.esta_caluroso()}")
print(f"¿Húmedo? {clima.esta_humedo()}")