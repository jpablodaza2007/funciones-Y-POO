def mcd(juan, daza):
    while daza:
        juan, daza = daza, juan % daza
    return juan

print(f"MCD de 48 y 18: {mcd(48, 18)}")
print(f"MCD de 100 y 50: {mcd(100, 50)}")