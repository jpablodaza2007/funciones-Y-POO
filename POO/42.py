import random

class Moneda:
    def __init__(self):
        self.juan = "cara"
    
    def lanzar(self):
        self.juan = random.choice(["cara", "cruz"])
        return self.juan
    
    def obtener_resultado(self):
        return self.juan

moneda = Moneda()
print("Lanzando moneda 10 veces:")
caras = 0
cruces = 0
for i in range(10):
    resultado = moneda.lanzar()
    print(f"Lanzamiento {i+1}: {resultado}")
    if resultado == "cara":
        caras += 1
    else:
        cruces += 1
print(f"\\nCaras: {caras}, Cruces: {cruces}")