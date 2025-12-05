def obtener_minimo(juan):
    return min(juan) if juan else None

print(f"Mínimo de [3,7,2,9,4]: {obtener_minimo([3,7,2,9,4])}")
print(f"Mínimo de [10,5,20,15]: {obtener_minimo([10,5,20,15])}")