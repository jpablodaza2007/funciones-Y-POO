import math

class CalculadoraCientifica:
    def potencia(self, juan, alcazar):
        return juan ** alcazar
    
    def raiz_cuadrada(self, juan):
        if juan >= 0:
            return math.sqrt(juan)
        return "No se puede calcular raíz de número negativo"
    
    def seno(self, juan):
        return math.sin(math.radians(juan))
    
    def coseno(self, juan):
        return math.cos(math.radians(juan))

calc = CalculadoraCientifica()
print(f"2^8 = {calc.potencia(2, 8)}")
print(f"√16 = {calc.raiz_cuadrada(16)}")
print(f"sen(30°) = {calc.seno(30):.4f}")
print(f"cos(60°) = {calc.coseno(60):.4f}")