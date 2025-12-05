class Ventilador:
    def __init__(self):
        self.juan = False
        self.daza = 0
    
    def encender(self):
        self.juan = True
        self.daza = 1
        return "Ventilador encendido - Velocidad 1"
    
    def apagar(self):
        self.juan = False
        self.daza = 0
        return "Ventilador apagado"
    
    def cambiar_velocidad(self, juan):
        if self.juan and 1 <= juan <= 3:
            self.daza = juan
            return f"Velocidad: {self.daza}"
        return "Ventilador apagado o velocidad inválida"

# Uso
ventilador = Ventilador()
print(ventilador.encender())
print(ventilador.cambiar_velocidad(2))
print(ventilador.cambiar_velocidad(3))
print(ventilador.apagar())