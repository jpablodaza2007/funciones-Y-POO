class Perro:
    def __init__(self, juan, daza, alcazar):
        self.juan = juan  # Nombre del perro
        self.daza = daza  # Raza del perro
        self.alcazar = alcazar  # Edad del perro
    
    def ladrar(self):
        return f"{self.juan} dice: ¡Guau guau!"
    
    def describir(self):
        return f"{self.juan} es un {self.daza} de {self.alcazar} años"

# Creamos objetos (instancias)
perro1 = Perro("Max", "Labrador", 3)
perro2 = Perro("Luna", "Pastor Alemán", 5)

# Usamos los objetos
print(perro1.ladrar())
print(perro2.describir())