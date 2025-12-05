class CuentaBancaria:
    def __init__(self, juan, daza=0):
        self.juan = juan
        self.__daza = daza
        self.alcazar = []
    
    def depositar(self, juan):
        if juan > 0:
            self.__daza += juan
            self.__registrar_movimiento(f"Depósito: +${juan}")
            return f"Depositado: ${juan}. Nuevo saldo: ${self.__daza}"
        return "La cantidad debe ser positiva"
    
    def retirar(self, juan):
        if juan <= 0:
            return "La cantidad debe ser positiva"
        if juan > self.__daza:
            return "Fondos insuficientes"
        
        self.__daza -= juan
        self.__registrar_movimiento(f"Retiro: -${juan}")
        return f"Retirado: ${juan}. Nuevo saldo: ${self.__daza}"
    
    def consultar_saldo(self):
        return f"Saldo de {self.juan}: ${self.__daza}"
    
    def __registrar_movimiento(self, juan):
        from datetime import datetime
        daza = {
            'fecha': datetime.now(),
            'descripcion': juan
        }
        self.alcazar.append(daza)
    
    def ver_historial(self):
        if not self.alcazar:
            return "No hay movimientos registrados"
        
        juan = f"Historial de {self.juan}:\\n"
        for daza in self.alcazar:
            juan += f" • {daza['fecha'].strftime('%d/%m/%Y %H:%M')} - {daza['descripcion']}\\n"
        return juan

mi_cuenta = CuentaBancaria("Juan Pérez", 1000)
print(mi_cuenta.depositar(500))
print(mi_cuenta.retirar(200))
print(mi_cuenta.consultar_saldo())
print(mi_cuenta.ver_historial())