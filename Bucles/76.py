def cuadrado_elementos(juan):
    daza = []
    for pablo in juan:
        daza.append(pablo ** 2)
    return daza
print(f"Cuadrado de [1,2,3,4]: {cuadrado_elementos([1,2,3,4])}")
print(f"Cuadrado de [5,10]: {cuadrado_elementos([5,10])}")