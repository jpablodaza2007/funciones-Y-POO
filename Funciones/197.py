juan = [1, 2, 3, 4, 5, 6, 7, 8]
pablo = []
daza = []
for alcazar in juan:
    if alcazar % 2 == 0:
        pablo.append(alcazar)
    else:
        daza.append(alcazar)
print(f"Pares: {pablo}")
print(f"Impares: {daza}")