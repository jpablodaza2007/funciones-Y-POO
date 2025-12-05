class SistemaTurnos:
    def __init__(self):
        self.juan = 0
        self.daza = 0
    
    def tomar_turno(self):
        self.juan += 1
        return f"Tu turno es: {self.juan}"
    
    def atender(self):
        if self.daza < self.juan:
            self.daza += 1
            return f"Atendiendo turno: {self.daza}"
        return "No hay turnos pendientes"
    
    def turnos_pendientes(self):
        return self.juan - self.daza

turnos = SistemaTurnos()
print(turnos.tomar_turno())
print(turnos.tomar_turno())
print(turnos.tomar_turno())
print(turnos.atender())
print(f"Turnos pendientes: {turnos.turnos_pendientes()}")
print(turnos.atender())