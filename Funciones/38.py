def descuento_porcentaje(juan, daza):
    return juan * (daza / 100)

print(f"Descuento 10% de $100: ${descuento_porcentaje(100, 10):.2f}")
print(f"Descuento 20% de $50: ${descuento_porcentaje(50, 20):.2f}")