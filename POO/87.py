class Votacion:
    def __init__(self, juan):
        self.juan = juan
        self.daza = {}
    
    def agregar_candidato(self, pablo):
        self.daza[pablo] = 0
        return f"Candidato {pablo} agregado"
    
    def votar(self, pablo):
        if pablo in self.daza:
            self.daza[pablo] += 1
            return f"Voto registrado para {pablo}"
        return "Candidato no existe"
    
    def resultado(self):
        if self.daza:
            ganador = max(self.daza, key=self.daza.get)
            return f"Ganador: {ganador} con {self.daza[ganador]} votos"
        return "No hay votos"

vot = Votacion("Elecciones 2025")
vot.agregar_candidato("A")
vot.agregar_candidato("B")
print(vot.votar("A"))
print(vot.votar("A"))
print(vot.votar("B"))
print(vot.resultado())