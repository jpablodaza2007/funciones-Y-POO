class BancoSimple:
    def __init__(self, juan):
        self.juan = juan
        self.daza = {}
    
    def crear_cuenta(self, pablo, saldo_inicial=0):
        self.daza[pablo] = saldo_inicial
        return f"Cuenta {pablo} creada con ${saldo_inicial}"
    
    def deposito(self, pablo, saldo_inicial):
        if pablo in self.daza:
            self.daza[pablo] += saldo_inicial
            return f"Depósito exitoso. Saldo: ${self.daza[pablo]}"
        return "Cuenta no existe"
    
    def consultar(self, pablo):
        if pablo in self.daza:
            return f"Saldo de cuenta {pablo}: ${self.daza[pablo]}"
        return "Cuenta no existe"

banco = BancoSimple("MiBanco")
print(banco.crear_cuenta("001", 1000))
print(banco.deposito("001", 500))
print(banco.consultar("001"))