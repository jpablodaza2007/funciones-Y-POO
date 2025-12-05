class PuertaAutomatica:
    def __init__(self):
        self.juan = False
        self.daza = False
    
    def abrir(self):
        self.juan = True
        return "Puerta abierta"
    
    def cerrar(self):
        self.juan = False
        return "Puerta cerrada"
    
    def bloquear(self):
        if not self.juan:
            self.daza = True
            return "Puerta bloqueada"
        return "Cierra la puerta primero"
    
    def desbloquear(self):
        self.daza = False
        return "Puerta desbloqueada"

puerta = PuertaAutomatica()
print(puerta.abrir())
print(puerta.cerrar())
print(puerta.bloquear())