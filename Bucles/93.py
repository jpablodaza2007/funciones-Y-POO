def es_primo(juan):
    if juan < 2:
        return False
    for daza in range(2, int(juan ** 0.5) + 1):
        if juan % daza == 0:
            return False
    return True

print(f"5 es primo: {es_primo(5)}")
print(f"10 es primo: {es_primo(10)}")
print(f"17 es primo: {es_primo(17)}")