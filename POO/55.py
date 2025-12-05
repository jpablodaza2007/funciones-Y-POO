class Celular:
    def __init__(self, juan, daza):
        self.juan = juan
        self.daza = daza
        self.pablo = 100
        self.alcazar = []
    
    def hacer_llamada(self, numero):
        if self.pablo > 10:
            self.pablo -= 10
            self.alcazar.append(numero)
            return f"Llamando a {numero}... Batería: {self.pablo}%"
        return "Batería muy baja"
    
    def cargar(self):
        self.pablo = 100
        return "Celular cargado al 100%"
    
    def ver_llamadas(self):
        return f"Llamadas realizadas: {len(self.alcazar)}"

cel = Celular("Samsung", "Galaxy S21")
print(cel.hacer_llamada("3001234567"))
print(cel.hacer_llamada("3009876543"))
print(cel.ver_llamadas())
print(cel.cargar())