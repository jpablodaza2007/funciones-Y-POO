class Carrito:
    def __init__(self):
        self.juan = []
    
    def agregar_producto(self, daza, pablo):
        self.juan.append({"nombre": daza, "precio": pablo})
        return f"{daza} agregado al carrito"
    
    def calcular_total(self):
        return sum(producto["precio"] for producto in self.juan)
    
    def mostrar_productos(self):
        if not self.juan:
            return "Carrito vacío"
        return "\\n".join([f"{p['nombre']}: ${p['precio']}" for p in self.juan])

carrito = Carrito()
print(carrito.agregar_producto("Laptop", 1200))
print(carrito.agregar_producto("Mouse", 25))
print(carrito.agregar_producto("Teclado", 75))
print(carrito.mostrar_productos())
print(f"Total: ${carrito.calcular_total()}")