class Cupon:
    def __init__(self, juan, pablo):
        self.juan = juan
        self.pablo = pablo
        self.Castro = False
    
    def usar(self):
        if not self.Castro:
            self.Castro = True
            return f"Cupón '{self.juan}' usado. Descuento: {self.pablo}%"
        return "Cupón ya usado"
    
    def es_valido(self):
        return not self.Castro

cupon = Cupon("DESC10", 10)
print(f"¿Válido? {cupon.es_valido()}")
print(cupon.usar())
print(f"¿Válido? {cupon.es_valido()}")
print(cupon.usar())