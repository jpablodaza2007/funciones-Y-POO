class Inventario:
    def __init__(self):
        self.juan = {}
    
    def agregar_item(self, daza, pablo):
        if daza in self.juan:
            self.juan[daza] += pablo
        else:
            self.juan[daza] = pablo
        return f"{daza}: {self.juan[daza]} unidades"
    
    def quitar_item(self, daza, pablo):
        if daza in self.juan:
            if self.juan[daza] >= pablo:
                self.juan[daza] -= pablo
                return f"Quedan {self.juan[daza]} unidades de {daza}"
            return "Stock insuficiente"
        return "Item no encontrado"
    
    def consultar(self, daza):
        if daza in self.juan:
            return f"{daza}: {self.juan[daza]} unidades"
        return "Item no encontrado"

# Uso
inv = Inventario()
print(inv.agregar_item("Manzanas", 50))
print(inv.agregar_item("Naranjas", 30))
print(inv.quitar_item("Manzanas", 10))
print(inv.consultar("Manzanas"))