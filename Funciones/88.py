def formato_moneda(juan, daza="$"):
    return f"{daza}{juan:,.2f}"

print(formato_moneda(1000))
print(formato_moneda(1500.50, "€"))