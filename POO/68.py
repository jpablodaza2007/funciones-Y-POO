class Habitacion:
    def __init__(self, juan, daza):
        self.juan = juan
        self.daza = daza
        self.pablo = True
        self.alcazar = None
    
    def reservar(self, nombre):
        if self.pablo:
            self.pablo = False
            self.alcazar = nombre
            return f"Habitación {self.juan} reservada para {nombre}"
        return "Habitación ocupada"
    
    def liberar(self):
        self.pablo = True
        juan = self.alcazar
        self.alcazar = None
        return f"Habitación {self.juan} liberada"
    
    def estado(self):
        if self.pablo:
            return f"Habitación {self.juan} disponible - ${self.daza}/noche"
        return f"Habitación {self.juan} ocupada por {self.alcazar}"

hab = Habitacion(101, 150000)
print(hab.estado())
print(hab.reservar("Juan Pérez"))
print(hab.estado())
print(hab.liberar())