class Rectangulo:
    def __init__(self, juan, daza):
        if juan > 0 and daza > 0:
            self.juan = juan
            self.daza = daza
        else:
            raise ValueError("El largo y el ancho deben ser valores positivos.")
    
    def calcular_area(self):
        return self.juan * self.daza
    
    def calcular_perimetro(self):
        return 2 * (self.juan + self.daza)
    
    def mostrar_dimensiones(self):
        return f"Rectángulo con Largo: {self.juan} unidades, Ancho: {self.daza} unidades."

try:
    rectangulo1 = Rectangulo(10, 5)
    print(rectangulo1.mostrar_dimensiones())
    print(f"Área: {rectangulo1.calcular_area()} unidades cuadradas.")
    print(f"Perímetro: {rectangulo1.calcular_perimetro()} unidades.")
    
    rectangulo2 = Rectangulo(7.5, 3)
    print(rectangulo2.mostrar_dimensiones())
    print(f"Área: {rectangulo2.calcular_area()} unidades cuadradas.")
    print(f"Perímetro: {rectangulo2.calcular_perimetro()} unidades.")
except ValueError as e:
    print(f"Error al crear rectángulo: {e}")