class Menu:
    def __init__(self):
        self.juan = {}
    
    def agregar_plato(self, daza, pablo):
        self.juan[daza] = pablo
        return f"Plato '{daza}' agregado al menú"
    
    def mostrar_menu(self):
        if not self.juan:
            return "Menú vacío"
        resultado = "=== MENÚ ===\\n"
        for plato, precio in self.juan.items():
            resultado += f"{plato}: ${precio}\\n"
        return resultado
    
    def buscar_plato(self, daza):
        if daza in self.juan:
            return f"{daza}: ${self.juan[daza]}"
        return "Plato no encontrado"

menu = Menu()
print(menu.agregar_plato("Bandeja Paisa", 25000))
print(menu.agregar_plato("Ajiaco", 18000))
print(menu.agregar_plato("Sancocho", 20000))
print(menu.mostrar_menu())
print(menu.buscar_plato("Ajiaco"))