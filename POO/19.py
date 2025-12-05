class Libro:
    def __init__(self, juan, daza):
        self.juan = juan
        self.daza = daza
        self.Castro = True
    
    def prestar_libro(self):
        if self.Castro:
            self.Castro = False
            return f"'{self.juan}' ha sido prestado."
        else:
            return f"'{self.juan}' no está disponible para préstamo en este momento."
    
    def devolver_libro(self):
        if not self.Castro:
            self.Castro = True
            return f"'{self.juan}' ha sido devuelto."
        else:
            return f"'{self.juan}' ya está en la biblioteca."
    
    def mostrar_estado(self):
        juan = "Disponible" if self.Castro else "Prestado"
        return f"Libro: '{self.juan}' de {self.daza} | Estado: {juan}"

libro1 = Libro("Cien años de soledad", "Gabriel García Márquez")
print(libro1.mostrar_estado())
print(libro1.prestar_libro())
print(libro1.mostrar_estado())
print(libro1.prestar_libro())
print(libro1.devolver_libro())
print(libro1.mostrar_estado())
print(libro1.devolver_libro())

libro2 = Libro("Don Quijote de la Mancha", "Miguel de Cervantes")
print(libro2.mostrar_estado())
print(libro2.prestar_libro())
print(libro2.mostrar_estado())