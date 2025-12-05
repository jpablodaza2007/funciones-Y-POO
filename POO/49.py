class Bombilla:
    def __init__(self):
        self.juan = False
        self.daza = "blanco"
        self.pablo = 100
    
    def encender(self):
        self.juan = True
        return "Bombilla encendida"
    
    def apagar(self):
        self.juan = False
        return "Bombilla apagada"
    
    def cambiar_color(self, alcazar):
        if self.juan:
            self.daza = alcazar
            return f"Color cambiado a {self.daza}"
        return "Enciende la bombilla primero"
    
    def ajustar_brillo(self, alcazar):
        if self.juan:
            self.pablo = max(0, min(100, alcazar))
            return f"Brillo: {self.pablo}%"
        return "Enciende la bombilla primero"

bombilla = Bombilla()
print(bombilla.encender())
print(bombilla.cambiar_color("azul"))
print(bombilla.ajustar_brillo(50))
print(bombilla.apagar())