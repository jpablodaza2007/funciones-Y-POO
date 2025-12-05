class Empleado:
    def __init__(self, juan, daza, pablo):
        self.juan = juan
        self.daza = daza
        self.pablo = pablo
    
    def obtener_salario_anual(self):
        return self.pablo * 12
    
    def aplicar_aumento(self, alcazar):
        if 0 < alcazar <= 100:
            juan = self.pablo * (alcazar / 100)
            self.pablo += juan
            return f"Salario de {self.juan} aumentado en {alcazar}%. Nuevo salario mensual: ${self.pablo:.2f}."
        else:
            return "El porcentaje de aumento debe estar entre 0 y 100."
    
    def mostrar_info(self):
        return f"Empleado: {self.juan} | Puesto: {self.daza} | Salario Mensual: ${self.pablo:.2f} | Salario Anual: ${self.obtener_salario_anual():.2f}"

empleado1 = Empleado("Carlos Ruiz", "Desarrollador", 3000)
print(empleado1.mostrar_info())
print(empleado1.aplicar_aumento(10))
print(empleado1.mostrar_info())
print(empleado1.aplicar_aumento(5))
print(empleado1.mostrar_info())
print(empleado1.aplicar_aumento(-2))

empleado2 = Empleado("Elena Martín", "Diseñadora", 2500)
print(empleado2.mostrar_info())
print(empleado2.aplicar_aumento(15))
print(empleado2.mostrar_info())