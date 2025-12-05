class Lampara:
    def __init__(self):
        self.juan = False
        self.daza = 0
    
    def encender(self):
        self.juan = True
        return "Lámpara encendida"
    
    def apagar(self):
        self.juan = False
        return "Lámpara apagada"
    
    def ajustar_intensidad(self, juan):
        if self.juan:
            self.daza = max(0, min(100, juan))
            return f"Intensidad: {self.daza}%"
        return "Enciende la lámpara primero"

lampara = Lampara()
print(lampara.encender())
print(lampara.ajustar_intensidad(75))
print(lampara.ajustar_intensidad(120))
print(lampara.apagar())
print(lampara.ajustar_intensidad(50))