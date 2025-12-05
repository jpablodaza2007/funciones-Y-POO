def numeros_pares(juan):
    daza = []
    for pablo in range(juan + 1):
        if pablo % 2 == 0:
            daza.append(pablo)
    return daza

print(f"Pares hasta 10: {numeros_pares(10)}")
print(f"Pares hasta 20: {numeros_pares(20)}")