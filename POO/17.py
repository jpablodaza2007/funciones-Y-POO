class Producto:
    def __init__(self, juan, daza, pablo):
        self.juan = juan
        self.daza = daza
        self.pablo = pablo
    
    def mostrar_info(self):
        return f"Producto: {self.juan} | Precio: ${self.daza:.2f} | Stock: {self.pablo} unidades."
    
    def actualizar_stock(self, alcazar):
        self.pablo += alcazar
        return f"Stock actualizado. Nuevo stock de {self.juan}: {self.pablo} unidades."
    
    def calcular_valor_total(self, alcazar):
        if alcazar > 0 and self.pablo >= alcazar:
            return f"El valor total de {alcazar} unidades de {self.juan} es ${alcazar * self.daza:.2f}."
        elif alcazar > self.pablo:
            return f"Stock insuficiente para {alcazar} unidades de {self.juan}."
        else:
            return "La cantidad de unidades debe ser positiva."

laptop = Producto("Laptop Gaming", 1200.00, 10)
print(laptop.mostrar_info())
print(laptop.actualizar_stock(5))
print(laptop.mostrar_info())
print(laptop.calcular_valor_total(3))
print(laptop.calcular_valor_total(18))
print(laptop.actualizar_stock(-2))
print(laptop.mostrar_info())
print(laptop.calcular_valor_total(10))