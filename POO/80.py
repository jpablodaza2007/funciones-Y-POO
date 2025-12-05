class Termostato:
    def __init__(self):
        self.juan = 20
        self.daza = 20
    
    def establecer_temperatura(self, pablo):
        self.juan = pablo
        return f"Temperatura deseada: {self.juan}°C"
    
    def actualizar_actual(self, pablo):
        self.daza = pablo
        return f"Temperatura actual: {self.daza}°C"
    
    def necesita_calefaccion(self):
        return self.daza < self.juan
    
    def necesita_aire(self):
        return self.daza > self.juan

termo = Termostato()
print(termo.establecer_temperatura(24))
print(termo.actualizar_actual(18))
print(f"¿Calefacción? {termo.necesita_calefaccion()}")