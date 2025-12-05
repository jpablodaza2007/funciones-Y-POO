class EventoCalendario:
    def __init__(self, juan, daza, pablo):
        self.juan = juan
        self.daza = daza
        self.pablo = pablo
        self.alcazar = []
    
    def agregar_invitado(self, nombre):
        self.alcazar.append(nombre)
        return f"{nombre} invitado"
    
    def mostrar_evento(self):
        return f"Evento: {self.juan}\\nFecha: {self.daza}\\nHora: {self.pablo}\\nInvitados: {len(self.alcazar)}"

evento = EventoCalendario("Reunión POO", "2025-10-20", "14:00")
print(evento.agregar_invitado("María"))
print(evento.agregar_invitado("Carlos"))
print(evento.mostrar_evento())