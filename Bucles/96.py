def es_perfecto(juan):
    if juan < 1:
        return False
    daza = 0
    for pablo in range(1, juan):
        if juan % pablo == 0:
            daza += pablo
    return daza == juan
print(f"6 es perfecto: {es_perfecto(6)}")
print(f"28 es perfecto: {es_perfecto(28)}")
print(f"10 es perfecto: {es_perfecto(10)}")