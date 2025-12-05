class Nota:
    def __init__(self, juan, daza):
        self.juan = juan
        self.daza = daza
    
    def editar(self, juan):
        self.daza = juan
        return "Nota editada"
    
    def mostrar(self):
        return f"Título: {self.juan}\\nContenido: {self.daza}"

# Uso
nota = Nota("Lista de compras", "Leche, pan, huevos")
print(nota.mostrar())
print(nota.editar("Leche, pan, huevos, queso, jamón"))
print(nota.mostrar())