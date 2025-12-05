def contar_digitos(juan):
    return len(str(abs(juan)))

print(f"Dígitos en 12345: {contar_digitos(12345)}")
print(f"Dígitos en 999: {contar_digitos(999)}")