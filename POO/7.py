class Empleado:
    empresa = "SENA Mosquera - CBA"
    
    def __init__(self, juan, daza, pablo):
        self.juan = juan
        self.daza = daza
        self.pablo = pablo
        self.alcazar = 0
    
    def registrar_horas(self, juan):
        self.alcazar += juan
        return f"{self.juan} trabajó {juan} horas"
    
    def calcular_salario(self):
        return self.pablo
    
    def __str__(self):
        return f"{self.juan} - ID: {self.daza}"

class Instructor(Empleado):
    def __init__(self, juan, daza, pablo, alcazar):
        super().__init__(juan, daza, pablo)
        self.especialidad = alcazar
        self.cursos_activos = []
        self.estudiantes_atendidos = 0
    
    def asignar_curso(self, juan):
        self.cursos_activos.append(juan)
        return f"Curso '{juan}' asignado a {self.juan}"
    
    def calcular_salario(self):
        juan = len(self.cursos_activos) * 200000
        daza = self.estudiantes_atendidos * 5000
        return self.pablo + juan + daza
    
    def __str__(self):
        return f"Instructor {super().__str__()} - {self.especialidad}"

class Administrativo(Empleado):
    def __init__(self, juan, daza, pablo, alcazar):
        super().__init__(juan, daza, pablo)
        self.departamento = alcazar
        self.proyectos_completados = 0
    
    def completar_proyecto(self, juan):
        self.proyectos_completados += 1
        return f"Proyecto '{juan}' completado por {self.juan}"
    
    def calcular_salario(self):
        juan = self.proyectos_completados * 150000
        return self.pablo + juan
    
    def __str__(self):
        return f"Administrativo {super().__str__()} - Dpto. {self.departamento}"

print("=== SISTEMA DE EMPLEADOS ===\\n")

instructor1 = Instructor("Iván Malaver", "ID001", 3000000, "Programación Python")
instructor2 = Instructor("María López", "ID002", 3000000, "Bases de Datos")
admin1 = Administrativo("Carlos Ruiz", "ID003", 2500000, "Recursos Humanos")

print(instructor1.asignar_curso("POO en Python"))
print(instructor1.asignar_curso("Django Avanzado"))
instructor1.estudiantes_atendidos = 45

print(instructor2.asignar_curso("SQL Básico"))
instructor2.estudiantes_atendidos = 30

print(admin1.completar_proyecto("Sistema de Nómina"))
print(admin1.completar_proyecto("Portal de Inscripciones"))

instructor1.registrar_horas(40)
admin1.registrar_horas(38)

print("\\n=== SALARIOS DEL MES ===")
print(f"{instructor1.juan}: ${instructor1.calcular_salario():,}")
print(f"{instructor2.juan}: ${instructor2.calcular_salario():,}")
print(f"{admin1.juan}: ${admin1.calcular_salario():,}")