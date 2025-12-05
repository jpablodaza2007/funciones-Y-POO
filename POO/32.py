class Cancion:
    def __init__(self, juan, daza, pablo):
        self.juan = juan
        self.daza = daza
        self.pablo = pablo
        self.Gonzalez = False
    
    def reproducir(self):
        self.Gonzalez = True
        return f"Reproduciendo: {self.juan} - {self.daza}"
    
    def pausar(self):
        self.Gonzalez = False
        return "Canción pausada"
    
    def mostrar_info(self):
        return f"{self.juan} - {self.daza} ({self.pablo} segundos)"
    
cancion = Cancion("Bohemian Rhapsody", "Queen", 354)
print(cancion.mostrar_info())
print(cancion.reproducir())
print(cancion.pausar())