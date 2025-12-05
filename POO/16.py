class Vehiculo:
    def __init__(self, juan, daza):
        self.juan = juan
        self.daza = daza
        self.Castro = 0
    
    def acelerar(self, incremento):
        if incremento > 0:
            self.Castro += incremento
            return f"El {self.juan} {self.daza} aceleró a {self.Castro} km/h."
        else:
            return "El incremento de velocidad debe ser positivo."
    
    def frenar(self, incremento):
        if incremento > 0:
            self.Castro = max(0, self.Castro - incremento)
            return f"El {self.juan} {self.daza} frenó a {self.Castro} km/h."
        else:
            return "El decremento de velocidad debe ser positivo."
    
    def obtener_velocidad(self):
        return f"Velocidad actual: {self.Castro} km/h."

coche = Vehiculo("Toyota", "Corolla")
print(coche.acelerar(50))
print(coche.acelerar(30))
print(coche.obtener_velocidad())
print(coche.frenar(40))
print(coche.frenar(100))
print(coche.obtener_velocidad())