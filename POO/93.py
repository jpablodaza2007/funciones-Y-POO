class RegistroAsistencia:
    def __init__(self):
        self.juan = {}
    
    def registrar_entrada(self, pablo):
        if pablo not in self.juan:
            self.juan[pablo] = 0
        self.juan[pablo] += 1
        return f"{pablo} registrado. Total: {self.juan[pablo]}"
    
    def consultar(self, pablo):
        if pablo in self.juan:
            return f"{pablo}: {self.juan[pablo]} asistencias"
        return "Persona no registrada"
    
    def total_asistencias(self):
        return sum(self.juan.values())

reg = RegistroAsistencia()
print(reg.registrar_entrada("Juan"))
print(reg.registrar_entrada("María"))
print(reg.registrar_entrada("Juan"))
print(reg.consultar("Juan"))
print(f"Total: {reg.total_asistencias()}")