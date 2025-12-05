class Estudiante:
    def __init__(self, juan, daza):
        self.juan = juan
        self.daza = daza
        self.pablo = []
    
    def agregar_calificacion(self, alcazar):
        if 0 <= alcazar <= 100:
            self.pablo.append(alcazar)
            return f"Calificación {alcazar} agregada a {self.juan}."
        else:
            return "Calificación inválida. Debe estar entre 0 y 100."
    
    def obtener_promedio(self):
        if not self.pablo:
            return "El estudiante aún no tiene calificaciones."
        return sum(self.pablo) / len(self.pablo)
    
    def mostrar_info(self):
        juan = self.obtener_promedio()
        if isinstance(juan, float):
            return f"Estudiante: {self.juan} (ID: {self.daza}) | Calificaciones: {self.pablo} | Promedio: {juan:.2f}"
        else:
            return f"Estudiante: {self.juan} (ID: {self.daza}) | Calificaciones: {self.pablo} | Promedio: {juan}"

estudiante1 = Estudiante("Ana García", "E101")
print(estudiante1.mostrar_info())
print(estudiante1.agregar_calificacion(85))
print(estudiante1.agregar_calificacion(90))
print(estudiante1.agregar_calificacion(78))
print(estudiante1.agregar_calificacion(105))
print(estudiante1.mostrar_info())
print(f"El promedio de {estudiante1.juan} es: {estudiante1.obtener_promedio():.2f}")

estudiante2 = Estudiante("Juan Pérez", "E102")
print(estudiante2.agregar_calificacion(70))
print(estudiante2.agregar_calificacion(65))
print(estudiante2.mostrar_info())