def agregar_mal(juan, daza=[]):
    daza.append(juan)
    return daza

print("INCORRECTO:")
print(agregar_mal(1))
print(agregar_mal(2))
print(agregar_mal(3))

def agregar_bien(juan, daza=None):
    if daza is None:
        daza = []
    daza.append(juan)
    return daza

print("\nCORRECTO:")
print(agregar_bien(1))
print(agregar_bien(2))
print(agregar_bien(3))