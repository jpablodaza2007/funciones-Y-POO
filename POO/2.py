class Coche:
    def __init__(self, juan, daza, alcazar=0):
        self.juan = juan
        self.daza = daza
        self.alcazar = alcazar
        self.gonzalez = False
coche1 = Coche("Toyota", "rojo")
coche2 = Coche("Ford", "azul", 50)
print(coche1.juan)
print(coche2.alcazar)