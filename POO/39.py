class Termometro:
    def __init__(self, juan=0):
        self.juan = juan
    
    def medir(self, daza):
        self.juan = daza
        return f"Temperatura medida: {self.juan}°C"
    
    def esta_fiebre(self):
        return self.juan > 37.5

termometro = Termometro()
print(termometro.medir(36.5))
print(f"¿Tiene fiebre? {termometro.esta_fiebre()}")
print(termometro.medir(38.5))
print(f"¿Tiene fiebre? {termometro.esta_fiebre()}")