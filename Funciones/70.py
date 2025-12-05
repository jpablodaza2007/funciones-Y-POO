def verificar_rango(juan, daza, pablo):
    return daza <= juan <= pablo

print(f"5 está entre 1 y 10: {verificar_rango(5, 1, 10)}")
print(f"15 está entre 1 y 10: {verificar_rango(15, 1, 10)}")