def numeros_pares_lista(juan):
    daza = []
    pablo = 0
    while pablo <= juan:
        if pablo % 2 == 0:
            daza.append(pablo)
        pablo += 1
    return daza
def numeros_pares_generador(juan):
    daza = 0
    while daza <= juan:
        if daza % 2 == 0:
            yield daza
        daza += 1
print("Primeros 5 pares con generador:")
for juan in list(numeros_pares_generador(1000000))[:5]:
    print(juan, end=" ")