class GaleriaArte:
    def __init__(self, juan):
        self.juan = juan
        self.daza = []
    
    def agregar_obra(self, pablo, alcazar, precio):
        self.daza.append({"titulo": pablo, "artista": alcazar, "precio": precio, "vendida": False})
        return f"Obra '{pablo}' agregada"
    
    def vender_obra(self, pablo):
        for obra in self.daza:
            if obra["titulo"] == pablo and not obra["vendida"]:
                obra["vendida"] = True
                return f"Obra '{pablo}' vendida por ${obra['precio']}"
        return "Obra no disponible"
    
    def obras_disponibles(self):
        return sum(1 for obra in self.daza if not obra["vendida"])
    
    def valor_total(self):
        return sum(obra["precio"] for obra in self.daza if not obra["vendida"])

galeria = GaleriaArte("Arte Moderno")
print(galeria.agregar_obra("Atardecer", "Juan Pérez", 5000000))
print(galeria.agregar_obra("Montañas", "Ana López", 3000000))
print(f"Obras disponibles: {galeria.obras_disponibles()}")
print(f"Valor total: ${galeria.valor_total()}")
print(galeria.vender_obra("Atardecer"))
print(f"Obras disponibles: {galeria.obras_disponibles()}")