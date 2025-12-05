class Playlist:
    def __init__(self, juan):
        self.juan = juan
        self.daza = []
        self.pablo = 0
    
    def agregar(self, alcazar):
        self.daza.append(alcazar)
        return f"'{alcazar}' agregada"
    
    def siguiente(self):
        if self.daza:
            self.pablo = (self.pablo + 1) % len(self.daza)
            return f"Reproduciendo: {self.daza[self.pablo]}"
        return "Playlist vacía"
    
    def anterior(self):
        if self.daza:
            self.pablo = (self.pablo - 1) % len(self.daza)
            return f"Reproduciendo: {self.daza[self.pablo]}"
        return "Playlist vacía"

pl = Playlist("Mis favoritas")
pl.agregar("Canción 1")
pl.agregar("Canción 2")
pl.agregar("Canción 3")
print(pl.siguiente())
print(pl.siguiente())
print(pl.anterior())