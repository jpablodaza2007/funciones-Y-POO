class Microondas:
    def __init__(self):
        self.juan = False
        self.daza = 0
        self.pablo = 100
    
    def abrir_puerta(self):
        self.juan = False
        return "Puerta abierta"
    
    def cerrar_puerta(self):
        self.juan = True
        return "Puerta cerrada"
    
    def programar(self, alcazar, potencia=100):
        if self.juan:
            self.daza = alcazar
            self.pablo = potencia
            return f"Programado: {self.daza}s a {self.pablo}% potencia"
        return "Cierra la puerta primero"
    
    def iniciar(self):
        if self.juan and self.daza > 0:
            return f"Calentando por {self.daza} segundos..."
        return "Programa el microondas primero"

micro = Microondas()
print(micro.cerrar_puerta())
print(micro.programar(120, 80))
print(micro.iniciar())