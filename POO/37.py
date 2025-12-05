class Alarma:
    def __init__(self, juan, daza):
        self.juan = juan
        self.daza = daza
        self.Castro = False
    
    def activar(self):
        self.Castro = True
        return f"Alarma activada para {self.juan}:{self.daza:02d}"
    
    def desactivar(self):
        self.Castro = False
        return "Alarma desactivada"
    
    def verificar_hora(self, juan, daza):
        if self.Castro and self.juan == juan and self.daza == daza:
            return "¡RING RING! ¡Hora de despertar!"
        return "No es hora de la alarma"

# Uso
alarma = Alarma(7, 30)
print(alarma.activar())
print(alarma.verificar_hora(7, 29))
print(alarma.verificar_hora(7, 30))
print(alarma.desactivar())