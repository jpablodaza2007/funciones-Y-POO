import random

class Dado:
    def __init__(self, juan=6):
        self.juan = juan
        self.daza = 1
    
    def lanzar(self):
        self.daza = random.randint(1, self.juan)
        return self.daza
    
    def obtener_valor(self):
        return self.daza

dado = Dado()
print("Lanzando dado...")
for i in range(5):
    print(f"Lanzamiento {i+1}: {dado.lanzar()}")

dado_10 = Dado(10)
print(f"\\nDado de 10 caras: {dado_10.lanzar()}")