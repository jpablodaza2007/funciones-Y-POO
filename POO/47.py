class Ascensor:
    def __init__(self, juan=10):
        self.juan = juan
        self.daza = 0
    
    def subir(self):
        if self.daza < self.juan:
            self.daza += 1
            return f"Piso actual: {self.daza}"
        return "Ya estás en el último piso"
    
    def bajar(self):
        if self.daza > 0:
            self.daza -= 1
            return f"Piso actual: {self.daza}"
        return "Ya estás en la planta baja"
    
    def ir_a_piso(self, Castro):
        if 0 <= Castro <= self.juan:
            self.daza = Castro
            return f"Has llegado al piso {self.daza}"
        return "Piso inválido"

ascensor = Ascensor(5)
print(ascensor.subir())
print(ascensor.subir())
print(ascensor.ir_a_piso(5))
print(ascensor.bajar())