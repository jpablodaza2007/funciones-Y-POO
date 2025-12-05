class RectanguloDibujo:
    def __init__(self, juan, daza):
        self.juan = juan
        self.daza = daza
    
    def dibujar(self):
        Castro = ""
        for i in range(self.daza):
            Castro += "*" * self.juan + "\\n"
        return Castro
    
    def area(self):
        return self.juan * self.daza

rect = RectanguloDibujo(5, 3)
print(rect.dibujar())
print(f"Área: {rect.area()}")