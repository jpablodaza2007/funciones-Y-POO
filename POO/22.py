class Mascota:
    def __init__(self, juan, daza):
        self.juan = juan
        self.daza = daza
        self.pablo = "Feliz"
    
    def alimentar(self):
        self.pablo = "Satisfecho"
        return f"{self.juan} ha sido alimentado y ahora está {self.pablo}."
    
    def jugar(self):
        self.pablo = "Animado"
        return f"{self.juan} ha jugado y ahora está {self.pablo}."
    
    def dormir(self):
        self.pablo = "Durmiendo"
        return f"{self.juan} se ha dormido y ahora está {self.pablo}."
    
    def mostrar_estado(self):
        return f"{self.juan}, tu {self.daza}, está {self.pablo}."

mascota1 = Mascota("Max", "Perro")
print(mascota1.mostrar_estado())
print(mascota1.alimentar())
print(mascota1.mostrar_estado())
print(mascota1.jugar())
print(mascota1.mostrar_estado())
print(mascota1.dormir())
print(mascota1.mostrar_estado())
print(mascota1.alimentar())

mascota2 = Mascota("Luna", "Gato")
print(mascota2.mostrar_estado())
print(mascota2.jugar())
print(mascota2.dormir())
print(mascota2.mostrar_estado())