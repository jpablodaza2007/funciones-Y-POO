juan = ["python", "es", "un", "lenguaje", "genial", "y", "poderoso"]

def longitud(pablo):
    return len(pablo)

daza = sorted(juan, key=longitud)
print("Con función normal:", daza)

alcazar = sorted(juan, key=lambda p: len(p))
print("Con lambda:", alcazar)