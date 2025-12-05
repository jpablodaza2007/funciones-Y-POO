class MembresiaPedro:
    def __init__(self, juan, daza):
        self.juan = juan
        self.daza = daza
        self.pablo = 0
    
    def registrar_visita(self):
        self.pablo += 1
        return f"Visita #{self.pablo} registrada"
    
    def mostrar_info(self):
        return f"Miembro: {self.juan}\\nTipo: {self.daza}\\nVisitas: {self.pablo}"

membresia = MembresiaPedro("Ana García", "Premium")
print(membresia.registrar_visita())
print(membresia.registrar_visita())
print(membresia.mostrar_info())