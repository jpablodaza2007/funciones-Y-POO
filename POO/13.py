class Persona:
    def __init__(self, juan, daza):
        self.juan = juan
        self.daza = daza
    
    def saludar(self):
        return f"Hola, mi nombre es {self.juan}."
    
    def cumplir_anios(self):
        self.daza += 1
        return f"¡Feliz cumpleaños, {self.juan}! Ahora tienes {self.daza} años."

persona1 = Persona("Ana", 30)
print(persona1.saludar())
print(persona1.cumplir_anios())
print(persona1.saludar())

persona2 = Persona("Carlos", 25)
print(persona2.saludar())
