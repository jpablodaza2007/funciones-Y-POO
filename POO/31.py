class Calendario:
    def __init__(self, juan, daza, pablo):
        self.juan = juan
        self.daza = daza
        self.pablo = pablo
    
    def mostrar_fecha(self):
        return f"{self.juan:02d}/{self.daza:02d}/{self.pablo}"
    
    def es_bisiesto(self):
        if self.pablo % 4 == 0 and (self.pablo % 100 != 0 or self.pablo % 400 == 0):
            return True
        return False

fecha = Calendario(18, 10, 2025)
print(fecha.mostrar_fecha())
print(f"¿Es bisiesto? {fecha.es_bisiesto()}")
fecha2 = Calendario(29, 2, 2024)
print(fecha2.mostrar_fecha())
print(f"¿Es bisiesto? {fecha2.es_bisiesto()}")