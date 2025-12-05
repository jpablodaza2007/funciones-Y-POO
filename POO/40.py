class ListaTareas:
    def __init__(self):
        self.juan = []
    
    def agregar_tarea(self, daza):
        self.juan.append({"tarea": daza, "completada": False})
        return f"Tarea '{daza}' agregada"
    
    def completar_tarea(self, daza):
        for tarea in self.juan:
            if tarea["tarea"] == daza:
                tarea["completada"] = True
                return f"Tarea '{daza}' completada"
        return "Tarea no encontrada"
    
    def mostrar_tareas(self):
        if not self.juan:
            return "No hay tareas"
        resultado = []
        for i, t in enumerate(self.juan, 1):
            estado = "✓" if t["completada"] else "✗"
            resultado.append(f"{i}. [{estado}] {t['tarea']}")
        return "\\n".join(resultado)

lista = ListaTareas()
print(lista.agregar_tarea("Estudiar POO"))
print(lista.agregar_tarea("Hacer ejercicio"))
print(lista.agregar_tarea("Cocinar"))
print(lista.mostrar_tareas())
print(lista.completar_tarea("Estudiar POO"))
print(lista.mostrar_tareas())