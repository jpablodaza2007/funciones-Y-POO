class SensorMovimiento:
    def __init__(self, juan):
        self.juan = juan
        self.daza = False
        self.alcazar = 0
    
    def detectar_movimiento(self):
        self.daza = True
        self.alcazar += 1
        return f"¡Movimiento detectado! Total: {self.alcazar}"
    
    def resetear(self):
        self.daza = False
        return "Sensor reseteado"
    
    def estado(self):
        return "Activo" if self.daza else "Inactivo"

sensor = SensorMovimiento("Entrada Principal")
print(sensor.detectar_movimiento())
print(f"Estado: {sensor.estado()}")
print(sensor.resetear())