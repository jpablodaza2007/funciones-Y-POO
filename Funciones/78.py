def obtener_maximo(juan):
    return max(juan) if juan else None

print(f"Máximo de [3,7,2,9,4]: {obtener_maximo([3,7,2,9,4])}")
print(f"Máximo de [10,5,20,15]: {obtener_maximo([10,5,20,15])}")