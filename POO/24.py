class Vehiculo:
    def __init__(self, juan, daza):
        self.juan = juan
        self.daza = daza
        self.pablo = 0
    
    def acelerar(self, alcazar):
        self.pablo += alcazar
        return f"{self.juan} {self.daza} acelera a {self.pablo} km/h."
    
    def frenar(self, alcazar):
        self.pablo = max(0, self.pablo - alcazar)
        return f"{self.juan} {self.daza} frena a {self.pablo} km/h."
    
    def mostrar_info(self):
        return f"Vehículo: {self.juan} {self.daza}, Velocidad actual: {self.pablo} km/h."

class Auto(Vehiculo):
    def __init__(self, juan, daza, pablo):
        super().__init__(juan, daza)
        self.alcazar = pablo
    
    def abrir_puertas(self):
        return f"El {self.juan} {self.daza} abre sus {self.alcazar} puertas."
    
    def acelerar(self, pablo):
        self.pablo += pablo * 1.2
        return f"El Auto {self.juan} {self.daza} rugió y aceleró a {self.pablo} km/h."

class Moto(Vehiculo):
    def __init__(self, juan, daza, pablo):
        super().__init__(juan, daza)
        self.alcazar = pablo
    
    def hacer_caballito(self):
        return f"La Moto {self.juan} {self.daza} está haciendo un caballito!"
    
    def acelerar(self, pablo):
        self.pablo += pablo * 1.5
        return f"La Moto {self.juan} {self.daza} se lanzó a {self.pablo} km/h."


vehiculo_generico = Vehiculo("Generica", "ModeloX")
print(vehiculo_generico.mostrar_info())
print(vehiculo_generico.acelerar(20))
print(vehiculo_generico.frenar(10))

auto1 = Auto("Toyota", "Corolla", 4)
print(auto1.mostrar_info())
print(auto1.abrir_puertas())
print(auto1.acelerar(30))
print(auto1.frenar(15))

moto1 = Moto("Honda", "CBR500R", "Deportivo")
print(moto1.mostrar_info())
print(moto1.hacer_caballito())
print(moto1.acelerar(40))
print(moto1.frenar(20))