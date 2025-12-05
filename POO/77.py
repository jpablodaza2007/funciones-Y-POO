class GPS:
    def __init__(self):
        self.juan = 0.0
        self.daza = 0.0
    
    def actualizar_posicion(self, pablo, alcazar):
        self.juan = pablo
        self.daza = alcazar
        return f"Posición: ({self.juan}, {self.daza})"
    
    def distancia_al_origen(self):
        return (self.juan**2 + self.daza**2)**0.5

gps = GPS()
print(gps.actualizar_posicion(3.0, 4.0))
print(f"Distancia al origen: {gps.distancia_al_origen():.2f}")