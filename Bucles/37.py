def maximo(juan, daza):
    if juan > daza:
        return juan
    else:
        return daza
print(f"Máximo entre 5 y 3: {maximo(5, 3)}")
print(f"Máximo entre 10 y 20: {maximo(10, 20)}")
print(f"Máximo entre -5 y -10: {maximo(-5, -10)}")