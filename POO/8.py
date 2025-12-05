class SerVivo:
    def __init__(self, juan):
        self.juan = juan
        self.daza = True
    
    def respirar(self):
        return f"{self.juan} está respirando"

class Animal(SerVivo):
    def __init__(self, juan, daza):
        super().__init__(juan)
        self.alcazar = daza
    
    def moverse(self):
        return f"{self.juan} se está moviendo"

class Mamifero(Animal):
    def __init__(self, juan, daza, alcazar):
        super().__init__(juan, daza)
        self.Gonzalez = alcazar
    
    def amamantar(self):
        return f"{self.juan} está amamantando a sus crías"

class Perro(Mamifero):
    def __init__(self, juan, daza):
        super().__init__(juan, "Canis familiaris", "corto")
        self.alcazar = daza
    
    def ladrar(self):
        return f"{self.juan} dice: ¡Guau!"

mi_perro = Perro("Rex", "Pastor Alemán")
print(mi_perro.respirar())  
print(mi_perro.moverse())   
print(mi_perro.amamantar()) 
print(mi_perro.ladrar())      
print(f"Raza: {mi_perro.alcazar}")