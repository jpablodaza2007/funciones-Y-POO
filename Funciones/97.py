def filtrar_menores(juan, daza):
    return [alcazar for alcazar in juan if alcazar < daza]

print(f"Menores que 5: {filtrar_menores([1,3,5,7,9], 5)}")
print(f"Menores que 15: {filtrar_menores([5,10,15,20], 15)}")