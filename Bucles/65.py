def numeros_impares(juan):
    daza = []
    for pablo in range(juan + 1):
        if pablo % 2 != 0:
            daza.append(pablo)
    return daza

print(f"Impares hasta 10: {numeros_impares(10)}")
print(f"Impares hasta 15: {numeros_impares(15)}")