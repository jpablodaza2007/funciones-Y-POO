def tabla_multiplicar(juan, daza=10):
    pablo = []
    for alcazar in range(1, daza + 1):
        pablo.append(f"{juan} x {alcazar} = {juan * alcazar}")
    return pablo

print("Tabla del 5:")
for fila in tabla_multiplicar(5):
    print(fila)

print("\\nTabla del 3 hasta 5:")
for fila in tabla_multiplicar(3, 5):
    print(fila)