def filtrar_positivos(juan):
    daza = []
    for pablo in juan:
        if pablo > 0:
            daza.append(pablo)
    return daza

print(f"Positivos de [1,-2,3,-4,5]: {filtrar_positivos([1,-2,3,-4,5])}")
print(f"Positivos de [-1,-2,-3,4,5]: {filtrar_positivos([-1,-2,-3,4,5])}")