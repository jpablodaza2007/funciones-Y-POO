juan = [10, 20, 30, 40, 50]
daza = 30
pablo = -1
for alcazar, valor in enumerate(juan):
    if valor == daza:
        pablo = alcazar
        break
print(f"Índice de {daza}: {pablo}")