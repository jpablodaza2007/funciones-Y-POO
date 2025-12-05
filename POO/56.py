class Tamagotchi:
    def __init__(self, juan):
        self.juan = juan
        self.daza = 50
        self.pablo = 50
        self.alcazar = 50
    
    def alimentar(self):
        self.daza = min(100, self.daza + 20)
        return f"{self.juan} alimentado. Hambre: {self.daza}%"
    
    def jugar(self):
        self.pablo = min(100, self.pablo + 20)
        self.daza = max(0, self.daza - 10)
        return f"{self.juan} jugando. Felicidad: {self.pablo}%"
    
    def dormir(self):
        self.alcazar = min(100, self.alcazar + 30)
        return f"{self.juan} durmiendo. Energía: {self.alcazar}%"
    
    def estado(self):
        return f"{self.juan} - Hambre:{self.daza}% Felicidad:{self.pablo}% Energía:{self.alcazar}%"

mascota = Tamagotchi("Pikachu")
print(mascota.estado())
print(mascota.alimentar())
print(mascota.jugar())
print(mascota.dormir())
print(mascota.estado())