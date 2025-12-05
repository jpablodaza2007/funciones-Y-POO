class Reproductor:
    def __init__(self):
        self.juan = []
        self.daza = None
        self.pablo = False
    
    def agregar_cancion(self, Gonzalez):
        self.juan.append(Gonzalez)
        return f"'{Gonzalez}' agregada a la playlist"
    
    def reproducir(self):
        if self.juan:
            self.daza = self.juan[0]
            self.pablo = True
            return f"Reproduciendo: {self.daza}"
        return "Playlist vacía"
    
    def pausar(self):
        self.pablo = False
        return "Música pausada"
    
    def siguiente(self):
        if self.juan and self.daza in self.juan:
            idx = self.juan.index(self.daza)
            if idx < len(self.juan) - 1:
                self.daza = self.juan[idx + 1]
                return f"Reproduciendo: {self.daza}"
        return "No hay más canciones"

player = Reproductor()
print(player.agregar_cancion("Song 1"))
print(player.agregar_cancion("Song 2"))
print(player.agregar_cancion("Song 3"))
print(player.reproducir())
print(player.siguiente())
print(player.pausar())