def precio_final(juan, daza):
    pablo = juan * (daza / 100)
    return juan - pablo

print(f"Precio $100 - 15% = ${precio_final(100, 15):.2f}")
print(f"Precio $200 - 25% = ${precio_final(200, 25):.2f}")