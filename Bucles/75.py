def doble_elementos(juan):
    daza = []
    for pablo in juan:
        daza.append(pablo * 2)
    return daza
print(f"Doble de [1,2,3,4]: {doble_elementos([1,2,3,4])}")
print(f"Doble de [5,10,15]: {doble_elementos([5,10,15])}")