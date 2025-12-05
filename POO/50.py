class Parqueadero:
    def __init__(self, juan=20):
        self.juan = juan
        self.daza = 0
        self.pablo = []
    
    def ingresar_vehiculo(self, alcazar):
        if self.daza < self.juan:
            self.pablo.append(alcazar)
            self.daza += 1
            return f"Vehículo {alcazar} ingresó. Espacios ocupados: {self.daza}/{self.juan}"
        return "Parqueadero lleno"
    
    def retirar_vehiculo(self, alcazar):
        if alcazar in self.pablo:
            self.pablo.remove(alcazar)
            self.daza -= 1
            return f"Vehículo {alcazar} retirado. Espacios ocupados: {self.daza}/{self.juan}"
        return "Vehículo no encontrado"
    
    def espacios_disponibles(self):
        return self.juan - self.daza

parking = Parqueadero(3)
print(parking.ingresar_vehiculo("ABC123"))
print(parking.ingresar_vehiculo("XYZ789"))
print(f"Espacios disponibles: {parking.espacios_disponibles()}")
print(parking.retirar_vehiculo("ABC123"))