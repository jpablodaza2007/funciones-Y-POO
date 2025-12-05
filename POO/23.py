class Animal:
    def __init__(self, juan):
        self.juan = juan
    
    def hacer_sonido(self):
        return "Un animal hace un sonido."
    
    def moverse(self):
        return f"{self.juan} se está moviendo."

class Perro(Animal):
    def __init__(self, juan, daza):
        super().__init__(juan)
        self.daza = daza
    
    def hacer_sonido(self):
        return "Guau, guau!"
    
    def ladrar(self):
        return f"{self.juan} está ladrando."

class Gato(Animal):
    def __init__(self, juan, daza):
        super().__init__(juan)
        self.daza = daza
    
    def hacer_sonido(self):
        return "Miau, miau."
    
    def maullar(self):
        return f"{self.juan} está maullando."

animal_generico = Animal("Bicho")
print(animal_generico.hacer_sonido())
print(animal_generico.moverse())

perro1 = Perro("Fido", "Golden Retriever")
print(perro1.hacer_sonido())
print(perro1.moverse())
print(perro1.ladrar())

gato1 = Gato("Garfield", "Naranja")
print(gato1.hacer_sonido())
print(gato1.moverse())
print(gato1.maullar())