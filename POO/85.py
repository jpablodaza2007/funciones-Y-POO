import random

class Sorteo:
    def __init__(self, juan):
        self.juan = juan
        self.daza = []
    
    def agregar_participante(self, pablo):
        self.daza.append(pablo)
        return f"{pablo} agregado al sorteo"
    
    def realizar_sorteo(self):
        if self.daza:
            alcazar = random.choice(self.daza)
            return f"¡Ganador: {alcazar}!"
        return "No hay participantes"

sorteo = Sorteo("Premio Mayor")
sorteo.agregar_participante("Juan")
sorteo.agregar_participante("María")
sorteo.agregar_participante("Carlos")
print(sorteo.realizar_sorteo())