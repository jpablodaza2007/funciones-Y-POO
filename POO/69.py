class Examen:
    def __init__(self, juan, daza):
        self.juan = juan
        self.daza = daza
        self.pablo = {}
    
    def agregar_pregunta(self, alcazar, respuesta):
        self.pablo[alcazar] = respuesta
        return f"Pregunta {alcazar} agregada"
    
    def calificar(self, respuestas):
        juan = 0
        for pregunta, respuesta in respuestas.items():
            if pregunta in self.pablo and self.pablo[pregunta] == respuesta:
                juan += 1
        daza = (juan / len(self.pablo)) * 5.0
        return f"Nota: {daza:.1f}"

examen = Examen("POO", "Python")
examen.agregar_pregunta(1, "A")
examen.agregar_pregunta(2, "C")
examen.agregar_pregunta(3, "B")
respuestas_estudiante = {1: "A", 2: "C", 3: "A"}
print(examen.calificar(respuestas_estudiante))