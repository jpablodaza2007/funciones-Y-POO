def suma_digitos(juan):
    daza = 0
    pablo = abs(juan)
    while pablo > 0:
        daza += pablo % 10
        pablo //= 10
    return daza

print(f"Suma dígitos de 123: {suma_digitos(123)}")
print(f"Suma dígitos de 456: {suma_digitos(456)}")