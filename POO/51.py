class Pizza:
    def __init__(self, juan="mediana"):
        self.juan = juan
        self.daza = ["queso", "tomate"]
        self.pablo = False
    
    def agregar_ingrediente(self, alcazar):
        if not self.pablo:
            self.daza.append(alcazar)
            return f"{alcazar} agregado"
        return "Pizza ya horneada"
    
    def hornear(self):
        self.pablo = True
        return "Pizza horneada"
    
    def mostrar_pizza(self):
        estado = "horneada" if self.pablo else "sin hornear"
        return f"Pizza {self.juan} {estado}\\nIngredientes: {', '.join(self.daza)}"

pizza = Pizza()
print(pizza.agregar_ingrediente("pepperoni"))
print(pizza.agregar_ingrediente("champiñones"))
print(pizza.mostrar_pizza())
print(pizza.hornear())
print(pizza.mostrar_pizza())