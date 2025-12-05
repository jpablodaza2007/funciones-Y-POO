def filtrar_negativos(juan):
    daza = []
    for pablo in juan:
        if pablo < 0:
            daza.append(pablo)
    return daza

print(f"Negativos de [1,-2,3,-4,5]: {filtrar_negativos([1,-2,3,-4,5])}")
print(f"Negativos de [-1,-2,-3,4,5]: {filtrar_negativos([-1,-2,-3,4,5])}")