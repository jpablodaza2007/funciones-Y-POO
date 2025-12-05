def primer_caracter(juan):
    return juan[0] if juan else ""

print(f"Primer carácter de 'Python': {primer_caracter('Python')}")
print(f"Primer carácter de 'Hola': {primer_caracter('Hola')}")