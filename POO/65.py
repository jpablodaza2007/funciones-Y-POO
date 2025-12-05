class Carta:
    def __init__(self, juan, daza):
        self.juan = juan  # número
        self.daza = daza  # palo
    
    def mostrar(self):
        return f"{self.juan} de {self.daza}"
    
    def valor(self):
        if self.juan in ['J', 'Q', 'K']:
            return 10
        elif self.juan == 'A':
            return 11
        return int(self.juan)

carta1 = Carta('A', 'Corazones')
carta2 = Carta('K', 'Diamantes')
carta3 = Carta('7', 'Tréboles')
print(carta1.mostrar())
print(f"Valor: {carta1.valor()}")
print(carta2.mostrar())
print(f"Valor: {carta2.valor()}")