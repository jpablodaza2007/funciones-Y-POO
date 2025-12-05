class Impresora:
    def __init__(self, juan):
        self.juan = juan
        self.daza = 100
        self.pablo = 0
    
    def imprimir(self, alcazar):
        if self.daza >= alcazar * 2:
            self.daza -= alcazar * 2
            self.pablo += alcazar
            return f"Imprimiendo {alcazar} páginas. Tinta: {self.daza}%"
        return "Tinta insuficiente"
    
    def recargar_tinta(self):
        self.daza = 100
        return "Tinta recargada"

imp = Impresora("HP LaserJet")
print(imp.imprimir(10))
print(imp.imprimir(20))
print(f"Páginas impresas: {imp.pablo}")