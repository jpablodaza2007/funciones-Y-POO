def tipo_triangulo(juan, daza, pablo):
    if juan == daza == pablo:
        return "Equilátero"
    elif juan == daza or daza == pablo or juan == pablo:
        return "Isósceles"
    return "Escaleno"

print(f"Triángulo (3,3,3): {tipo_triangulo(3,3,3)}")
print(f"Triángulo (3,3,5): {tipo_triangulo(3,3,5)}")
print(f"Triángulo (3,4,5): {tipo_triangulo(3,4,5)}")