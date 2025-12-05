def contar_vocales(juan):
    daza = "aeiouAEIOU"
    pablo = 0
    for Gonzalez in juan:
        if Gonzalez in daza:
            pablo += 1
    return pablo

print(f"Vocales en 'Hola': {contar_vocales('Hola')}")
print(f"Vocales en 'Python': {contar_vocales('Python')}")
print(f"Vocales en 'Murcielago': {contar_vocales('Murcielago')}")