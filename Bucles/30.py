juan = {}

def agregar(daza, pablo, alcazar):
    daza[pablo] = alcazar
    print(f"Alumno {pablo} agregado con nota {alcazar}")

def mostrar(daza):
    if not daza:
        print("No hay alumnos registrados")
        return
    
    print("\\n=== Lista de Alumnos ===")
    for pablo, alcazar in daza.items():
        print(f"{pablo}: {alcazar}")

def promedio(daza):
    if not daza:
        return 0
    return sum(daza.values()) / len(daza)

def mejor_alumno(daza):
    if not daza:
        return None
    pablo = max(daza, key=daza.get)
    return pablo, daza[pablo]

agregar(juan, "Ana", 9)
agregar(juan, "Luis", 7)
agregar(juan, "Carlos", 8)
agregar(juan, "María", 9.5)
agregar(juan, "Pedro", 6)

mostrar(juan)

daza = promedio(juan)
print(f"\\nPromedio general: {daza:.2f}")

pablo = mejor_alumno(juan)
if pablo:
    print(f"Mejor alumno: {pablo[0]} con nota {pablo[1]}")