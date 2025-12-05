class TiendaOnline:
    def __init__(self, juan):
        self.juan = juan
        self.daza = {}
        self.pablo = 0
    
    def agregar_producto(self, alcazar, precio, stock):
        self.daza[alcazar] = {"precio": precio, "stock": stock}
        return f"Producto '{alcazar}' agregado"
    
    def vender(self, alcazar, cantidad):
        if alcazar in self.daza:
            if self.daza[alcazar]["stock"] >= cantidad:
                self.daza[alcazar]["stock"] -= cantidad
                total = self.daza[alcazar]["precio"] * cantidad
                self.pablo += total
                return f"Venta realizada: ${total}"
            return "Stock insuficiente"
        return "Producto no encontrado"
    
    def reporte_ventas(self):
        return f"Total vendido: ${self.pablo}"

tienda = TiendaOnline("TechStore")
print(tienda.agregar_producto("Laptop", 1200, 10))
print(tienda.agregar_producto("Mouse", 25, 50))
print(tienda.vender("Laptop", 2))
print(tienda.vender("Mouse", 5))
print(tienda.reporte_ventas())