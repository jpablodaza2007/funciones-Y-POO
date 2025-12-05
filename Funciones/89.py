def redondear_numero(juan, daza=2):
    return round(juan, daza)

print(f"3.14159 redondeado: {redondear_numero(3.14159)}")
print(f"3.14159 con 4 decimales: {redondear_numero(3.14159, 4)}")