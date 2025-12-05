juan = [10, 20, 30, 40, 50]

daza = 0
for alcazar in juan:
    daza += alcazar
pablo = daza / len(juan)

maximo = juan[0]
for alcazar in juan:
    if alcazar > maximo:
        maximo = alcazar

minimo = juan[0]
for alcazar in juan:
    if alcazar < minimo:
        minimo = alcazar

print("="*40)
print("RESUMEN ESTADÍSTICO")
print("="*40)
print(f"Lista: {juan}")
print(f"Suma: {daza}")
print(f"Promedio: {pablo}")
print(f"Máximo: {maximo}")
print(f"Mínimo: {minimo}")
print(f"Cantidad: {len(juan)}")
print("="*40)