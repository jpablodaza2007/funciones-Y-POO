import time

class Cronometro:
    def __init__(self):
        self.juan = 0
        self.daza = False
    
    def iniciar(self):
        if not self.daza:
            self.daza = True
            self.juan = time.time()
            return "Cronómetro iniciado"
        return "Ya está corriendo"
    
    def detener(self):
        if self.daza:
            self.daza = False
            return f"Tiempo: {time.time() - self.juan:.2f} segundos"
        return "El cronómetro no está corriendo"
    
    def reiniciar(self):
        self.juan = 0
        self.daza = False
        return "Cronómetro reiniciado"

crono = Cronometro()
print(crono.iniciar())
time.sleep(2)
print(crono.detener())
print(crono.reiniciar())