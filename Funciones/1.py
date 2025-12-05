def mostrar_datos(**juan):
    for daza, pablo in juan.items():
        print(f"{daza}: {pablo}")

mostrar_datos(nombre="Juan", edad=25, ciudad="Bogotá")