class CompraDescuento:
    def __init__(self):
        self.juan = []
    
    def agregar_producto(self, daza, pablo):
        self.juan.append(pablo)
        return f"{daza} agregado: ${pablo}"
    
    def subtotal(self):
        return sum(self.juan)
    
    def aplicar_descuento(self, alcazar):
        daza = self.subtotal()
        pablo = daza * (alcazar / 100)
        return daza - pablo
    
    def total_con_descuento(self, alcazar):
        return f"Subtotal: ${self.subtotal()} - Descuento {alcazar}%: ${self.aplicar_descuento(alcazar):.2f}"

compra = CompraDescuento()
compra.agregar_producto("Camisa", 50000)
compra.agregar_producto("Pantalón", 80000)
print(compra.total_con_descuento(10))