class Reloj:
    def __init__(self, juan=0, daza=0):
        self.juan = juan % 24
        self.daza = daza % 60
    
    def mostrar_hora(self):
        return f"{self.juan:02d}:{self.daza:02d}"
    
    def avanzar_minuto(self):
        self.daza += 1
        if self.daza >= 60:
            self.daza = 0
            self.juan = (self.juan + 1) % 24
        return self.mostrar_hora()
    
    def avanzar_hora(self):
        self.juan = (self.juan + 1) % 24
        return self.mostrar_hora()

reloj = Reloj(23, 58)
print(f"Hora actual: {reloj.mostrar_hora()}")
print(f"Avanza 1 minuto: {reloj.avanzar_minuto()}")
print(f"Avanza 1 minuto: {reloj.avanzar_minuto()}")
print(f"Avanza 1 hora: {reloj.avanzar_hora()}")