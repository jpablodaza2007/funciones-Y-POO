def saludar_personalizado(juan, daza="español"):
    if daza == "español":
        return f"¡Hola {juan}!"
    elif daza == "inglés":
        return f"Hello {juan}!"
    elif daza == "francés":
        return f"Bonjour {juan}!"
    else:
        return f"Hola {juan}!"

print(saludar_personalizado("Ana"))
print(saludar_personalizado("John", "inglés"))
print(saludar_personalizado("Pierre", "francés"))