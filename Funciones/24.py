def dividir(juan, daza):
    if daza != 0:
        return juan / daza
    return "No se puede dividir por cero"

print(f"10 / 2 = {dividir(10, 2)}")
print(f"15 / 3 = {dividir(15, 3)}")