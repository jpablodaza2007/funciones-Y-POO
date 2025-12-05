class Encuesta:
    def __init__(self, juan):
        self.juan = juan
        self.daza = 0
        self.pablo = 0
        self.alcazar = 0
    
    def responder_si(self):
        self.daza += 1
        return "Respuesta registrada: Sí"
    
    def responder_no(self):
        self.pablo += 1
        return "Respuesta registrada: No"
    
    def responder_nose(self):
        self.alcazar += 1
        return "Respuesta registrada: No sé"
    
    def resultados(self):
        total = self.daza + self.pablo + self.alcazar
        if total == 0:
            return "Sin respuestas"
        return f"Sí: {self.daza} | No: {self.pablo} | No sé: {self.alcazar}"

enc = Encuesta("¿Te gusta Python?")
print(enc.responder_si())
print(enc.responder_si())
print(enc.responder_no())
print(enc.resultados())