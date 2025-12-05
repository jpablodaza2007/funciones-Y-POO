def precio_con_iva(juan, daza=19):
    return juan + (juan * daza / 100)

print(f"Precio $100 con IVA: ${precio_con_iva(100):.2f}")
print(f"Precio $50 con IVA 21%: ${precio_con_iva(50, 21):.2f}")