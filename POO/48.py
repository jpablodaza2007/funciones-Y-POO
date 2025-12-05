import random

class DadoMemoria:
    def __init__(self):
        self.juan = []
    
    def lanzar(self):
        Sebastian = random.randint(1, 6)
        self.juan.append(Sebastian)
        return Sebastian
    
    def mostrar_historial(self):
        return f"Historial: {self.juan}"
    
    def promedio(self):
        if self.juan:
            return sum(self.juan) / len(self.juan)
        return 0

dado = DadoMemoria()
for i in range(5):
    print(f"Lanzamiento: {dado.lanzar()}")
print(dado.mostrar_historial())
print(f"Promedio: {dado.promedio():.2f}")