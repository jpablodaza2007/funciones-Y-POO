class Televisor:
    def __init__(self):
        self.juan = False
        self.daza = 1
        self.pablo = 50
    
    def encender(self):
        self.juan = True
        return "Televisor encendido"
    
    def apagar(self):
        self.juan = False
        return "Televisor apagado"
    
    def subir_canal(self):
        if self.juan:
            self.daza += 1
            return f"Canal: {self.daza}"
        return "El televisor está apagado"
    
    def bajar_canal(self):
        if self.juan:
            self.daza = max(1, self.daza - 1)
            return f"Canal: {self.daza}"
        return "El televisor está apagado"
    
    def cambiar_volumen(self, juan):
        if self.juan:
            self.pablo = max(0, min(100, self.pablo + juan))
            return f"Volumen: {self.pablo}"
        return "El televisor está apagado"

tv = Televisor()
print(tv.encender())
print(tv.subir_canal())
print(tv.subir_canal())
print(tv.cambiar_volumen(10))
print(tv.apagar())