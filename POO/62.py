from datetime import datetime, timedelta

class TicketEstacionamiento:
    def __init__(self, juan):
        self.juan = juan
        self.daza = datetime.now()
        self.pablo = None
    
    def salir(self):
        self.pablo = datetime.now()
        alcazar = (self.pablo - self.daza).seconds // 60
        return f"Tiempo: {alcazar} minutos"
    
    def calcular_costo(self):
        if self.pablo:
            juan = (self.pablo - self.daza).seconds // 60
            daza = (juan // 60) * 5000
            pablo = (juan % 60) * 100
            return daza + pablo
        return 0

# Uso
ticket = TicketEstacionamiento("ABC123")
print(f"Entrada registrada para {ticket.juan}")
# Simulación de tiempo
ticket.pablo = ticket.daza + timedelta(hours=2, minutes=30)
print(ticket.salir())
print(f"Costo: ${ticket.calcular_costo()}")