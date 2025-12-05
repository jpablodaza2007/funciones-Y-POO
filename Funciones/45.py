def nombre_completo(juan, daza, pablo=""):
    if pablo:
        return f"{juan} {daza} {pablo}"
    return f"{juan} {daza}"

print(nombre_completo("Juan", "Pérez"))
print(nombre_completo("Ana", "García", "López"))