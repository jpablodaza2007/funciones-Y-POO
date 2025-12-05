def evaluar(juan, daza):
    if daza >= 6:
        return juan + " aprobado"
    else:
        return juan + " reprobado"

print(evaluar("Ana", 8))
print(evaluar("Luis", 5))
print(evaluar("María", 6))
print(evaluar("Carlos", 4.5))