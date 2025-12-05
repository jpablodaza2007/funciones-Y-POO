class PedidoRestaurante:
    def __init__(self, juan):
        self.juan = juan
        self.daza = []
        self.pablo = "pendiente"
    
    def agregar_item(self, alcazar, precio):
        self.daza.append({"item": alcazar, "precio": precio})
        return f"{alcazar} agregado"
    
    def calcular_total(self):
        return sum(item["precio"] for item in self.daza)
    
    def cambiar_estado(self, alcazar):
        self.pablo = alcazar
        return f"Estado: {self.pablo}"

pedido = PedidoRestaurante("Mesa 5")
print(pedido.agregar_item("Pizza", 25000))
print(pedido.agregar_item("Gaseosa", 5000))
print(f"Total: ${pedido.calcular_total()}")
print(pedido.cambiar_estado("en preparación"))