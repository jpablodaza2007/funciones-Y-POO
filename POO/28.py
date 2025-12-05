class Contador:
    def __init__(self, juan=0):
        self.juan = juan
    
    def incrementar(self):
        self.juan += 1
        return self.juan
    
    def decrementar(self):
        self.juan -= 1
        return self.juan
    
    def reiniciar(self):
        self.juan = 0
        return "Contador reiniciado"
    
    def valor_actual(self):
        return self.juan

contador = Contador()
print(f"Valor: {contador.valor_actual()}")
print(f"Incrementar: {contador.incrementar()}")
print(f"Incrementar: {contador.incrementar()}")
print(f"Incrementar: {contador.incrementar()}")
print(f"Decrementar: {contador.decrementar()}")
print(f"Valor: {contador.valor_actual()}")
print(contador.reiniciar())