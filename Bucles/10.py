def mostrar_datos(**juan):
    print("Información recibida:")
    for daza, pablo in juan.items():
        print(f"  {daza}: {pablo}")

mostrar_datos(nombre="Ana", edad=20, ciudad="Bogotá")
print()
mostrar_datos(producto="Laptop", precio=1500000, marca="Dell", año=2023)