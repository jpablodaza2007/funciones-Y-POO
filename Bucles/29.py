def contador_hasta(juan):
    print("Inicio del generador")
    daza = 1
    while daza <= juan:
        print(f"A punto de devolver {daza}")
        yield daza
        print(f"Reanudando después de devolver {daza}")
        daza += 1
    print("Fin del generador")

for pablo in contador_hasta(3):
    print(f"  Recibí: {pablo}")