class Horno:
    def __init__(self):
        self.juan = False
        self.daza = 0
        self.pablo = 0
    
    def encender(self, alcazar):
        self.juan = True
        self.daza = alcazar
        return f"Horno encendido a {self.daza}°C"
    
    def apagar(self):
        self.juan = False
        self.daza = 0
        return "Horno apagado"
    
    def cocinar(self, juan):
        if self.juan:
            self.pablo = juan
            return f"Cocinando por {self.pablo} minutos"
        return "Enciende el horno primero"

horno = Horno()
print(horno.encender(180))
print(horno.cocinar(45))
print(horno.apagar())