class CajaRegistradora:
    def __init__(self):
        self.juan = 0
        self.daza = []
    
    def agregar_venta(self, alcazar):
        self.juan += alcazar
        self.daza.append(alcazar)
        return f"Venta registrada: ${alcazar}"
    
    def total_ventas(self):
        return f"Total del día: ${self.juan}"
    
    def cantidad_transacciones(self):
        return len(self.daza)
    
    def cerrar_caja(self):
        juan = self.juan
        self.juan = 0
        self.daza = []
        return f"Caja cerrada. Total recaudado: ${juan}"

caja = CajaRegistradora()
print(caja.agregar_venta(50))
print(caja.agregar_venta(75))
print(caja.agregar_venta(120))
print(caja.total_ventas())
print(f"Transacciones: {caja.cantidad_transacciones()}")
print(caja.cerrar_caja())