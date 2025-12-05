def contar_menores(juan, daza):
    return sum(1 for alcazar in juan if alcazar < daza)

print(f"Menores que 5 en [1,3,5,7,9]: {contar_menores([1,3,5,7,9], 5)}")
print(f"Menores que 15 en [5,10,15,20]: {contar_menores([5,10,15,20], 15)}")