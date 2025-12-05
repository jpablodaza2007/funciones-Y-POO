class Calculadora:
    def __init__(self):
        pass
    
    def sumar(self, juan, daza):
        return juan + daza
    
    def restar(self, juan, daza):
        return juan - daza
    
    def multiplicar(self, juan, daza):
        return juan * daza
    
    def dividir(self, juan, daza):
        if daza != 0:
            return juan / daza
        else:
            return "Error: División por cero no permitida."

calc = Calculadora()
print(f"5 + 3 = {calc.sumar(5, 3)}")
print(f"10 - 4 = {calc.restar(10, 4)}")
print(f"6 * 7 = {calc.multiplicar(6, 7)}")
print(f"20 / 5 = {calc.dividir(20, 5)}")
print(f"10 / 0 = {calc.dividir(10, 0)}")