from abc import ABC, abstractmethod

class Vehiculo(ABC):
    def __init__(self, juan, daza):
        self.juan = juan
        self.daza = daza
        self.pablo = False
    
    @abstractmethod
    def acelerar(self):
        pass
    
    @abstractmethod
    def frenar(self):
        pass
    
    def encender(self):
        self.pablo = True
        return f"{self.juan} {self.daza} encendido"
    
    def apagar(self):
        self.pablo = False
        return f"{self.juan} {self.daza} apagado"

class Automovil(Vehiculo):
    def __init__(self, juan, daza, pablo):
        super().__init__(juan, daza)
        self.Gonzalez = pablo
        self.velocidad = 0
    
    def acelerar(self):
        if self.pablo:
            self.velocidad += 10
            return f"Automóvil acelerando a {self.velocidad} km/h"
        return "Debes encender el vehículo primero"
    
    def frenar(self):
        self.velocidad = max(0, self.velocidad - 10)
        return f"Frenando. Velocidad: {self.velocidad} km/h"

class Motocicleta(Vehiculo):
    def __init__(self, juan, daza, pablo):
        super().__init__(juan, daza)
        self.Gonzalez = pablo
        self.velocidad = 0
    
    def acelerar(self):
        if self.pablo:
            self.velocidad += 15
            return f"Moto acelerando a {self.velocidad} km/h"
        return "Debes encender el vehículo primero"
    
    def frenar(self):
        self.velocidad = max(0, self.velocidad - 15)
        return f"Frenando. Velocidad: {self.velocidad} km/h"

auto = Automovil("Toyota", "Corolla", 4)
moto = Motocicleta("Yamaha", "MT-07", 700)

print(auto.encender())
print(auto.acelerar())
print(auto.acelerar())
print(auto.frenar())

print("\\n" + moto.encender())
print(moto.acelerar())
print(moto.frenar())