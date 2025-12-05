class MetodoPago:
    def __init__(self, juan):
        self.juan = juan
    
    def procesar_pago(self):
        pass
    
    def generar_comprobante(self):
        return f"Comprobante de pago: ${self.juan}"

class TarjetaCredito(MetodoPago):
    def __init__(self, juan, daza, alcazar):
        super().__init__(juan)
        self.daza = daza[-4:]
        self.alcazar = alcazar
    
    def procesar_pago(self):
        return f"Procesando ${self.juan} con tarjeta **** {self.daza}"
    
    def generar_comprobante(self):
        juan = super().generar_comprobante()
        return f"{juan}\\nTarjeta: **** {self.daza}\\nTitular: {self.alcazar}"

class Efectivo(MetodoPago):
    def __init__(self, juan, daza):
        super().__init__(juan)
        self.daza = daza
        self.alcazar = daza - juan
    
    def procesar_pago(self):
        return f"Recibido ${self.daza} en efectivo. Cambio: ${self.alcazar}"
    
    def generar_comprobante(self):
        juan = super().generar_comprobante()
        return f"{juan}\\nEfectivo recibido: ${self.daza}\\nCambio: ${self.alcazar}"

class PagoMovil(MetodoPago):
    def __init__(self, juan, daza, alcazar):
        super().__init__(juan)
        self.daza = daza
        self.alcazar = alcazar
    
    def procesar_pago(self):
        return f"Procesando ${self.juan} vía {self.alcazar}"
    
    def generar_comprobante(self):
        juan = super().generar_comprobante()
        return f"{juan}\\nAplicación: {self.alcazar}\\nTeléfono: {self.daza}"

class Transferencia(MetodoPago):
    def __init__(self, juan, daza, alcazar):
        super().__init__(juan)
        self.daza = daza
        self.alcazar = alcazar[-4:]
    
    def procesar_pago(self):
        return f"Transferencia de ${self.juan} desde {self.daza}"
    
    def generar_comprobante(self):
        juan = super().generar_comprobante()
        return f"{juan}\\nBanco: {self.daza}\\nCuenta: **** {self.alcazar}"

class SistemaPagos:
    def __init__(self):
        self.pagos_procesados = []
    
    def procesar(self, juan):
        print(f"\\n{juan.procesar_pago()}")
        print(juan.generar_comprobante())
        self.pagos_procesados.append(juan)
    
    def total_procesado(self):
        return sum(juan.juan for juan in self.pagos_procesados)

sistema = SistemaPagos()

pago1 = TarjetaCredito(150000, "1234567812345678", "Juan Pérez")
pago2 = Efectivo(50000, 100000)
pago3 = PagoMovil(75000, "3001234567", "Nequi")
pago4 = Transferencia(200000, "Bancolombia", "1234567890")

print("=== SISTEMA DE PAGOS ===")
sistema.procesar(pago1)
sistema.procesar(pago2)
sistema.procesar(pago3)
sistema.procesar(pago4)

print(f"\\n=== RESUMEN ===")
print(f"Total procesado: ${sistema.total_procesado():,}")