def agregar_elemento(juan, daza):
    juan.append(daza)
    return juan

daza = [1, 2, 3]
print(f"Agregar 4: {agregar_elemento(daza, 4)}")