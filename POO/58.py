import random

class JuegoAdivinanza:
    def __init__(self):
        self.juan = random.randint(1, 100)
        self.daza = 0
    
    def adivinar(self, pablo):
        self.daza += 1
        if pablo < self.juan:
            return "Muy bajo"
        elif pablo > self.juan:
            return "Muy alto"
        else:
            return f"¡Correcto! Lo adivinaste en {self.daza} intentos"
    
    def reiniciar(self):
        self.juan = random.randint(1, 100)
        self.daza = 0
        return "Juego reiniciado"

juego = JuegoAdivinanza()
print(juego.adivinar(50))
print(juego.adivinar(75))
print(juego.adivinar(60))