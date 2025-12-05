class Figura:
    def area(self):
        pass
    
    def perimetro(self):
        pass

class Circulo(Figura):
    def __init__(self, juan):
        self.juan = juan
    
    def area(self):
        return 3.1416 * self.juan ** 2
    
    def perimetro(self):
        return 2 * 3.1416 * self.juan

class Cuadrado(Figura):
    def __init__(self, juan):
        self.juan = juan
    
    def area(self):
        return self.juan ** 2
    
    def perimetro(self):
        return 4 * self.juan

class Rectangulo(Figura):
    def __init__(self, juan, daza):
        self.juan = juan
        self.daza = daza
    
    def area(self):
        return self.juan * self.daza
    
    def perimetro(self):
        return 2 * (self.juan + self.daza)

class Triangulo(Figura):
    def __init__(self, juan, daza, pablo, alcazar, lado3):
        self.juan = juan
        self.daza = daza
        self.pablo = pablo
        self.alcazar = alcazar
        self.lado3 = lado3
    
    def area(self):
        return (self.juan * self.daza) / 2
    
    def perimetro(self):
        return self.pablo + self.alcazar + self.lado3

def mostrar_info_figura(juan):
    daza = juan.__class__.__name__
    print(f"\\n{daza}:")
    print(f" Área: {juan.area():.2f}")
    print(f" Perímetro: {juan.perimetro():.2f}")

figuras = [
    Circulo(5),
    Cuadrado(4),
    Rectangulo(6, 3),
    Triangulo(4, 5, 4, 5, 6)
]

print("=== CALCULADORA DE FIGURAS ===")
for juan in figuras:
    mostrar_info_figura(juan)