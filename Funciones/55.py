def empieza_con(juan, daza):
    return juan.startswith(daza)

print(f"'Python' empieza con 'Py': {empieza_con('Python', 'Py')}")
print(f"'Hola' empieza con 'Ho': {empieza_con('Hola', 'Ho')}")