juan = [4, 8, 15, 16, 23, 42]
daza = 16
encontrado = False
for pablo in juan:
    if pablo == daza:
        encontrado = True
        break
print(f"¿Se encontró el número {daza}? {encontrado}")