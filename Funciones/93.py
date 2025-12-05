def multiplicar_lista(juan):
    daza = 1
    for alcazar in juan:
        daza *= alcazar
    return daza

print(f"Producto de [2,3,4]: {multiplicar_lista([2,3,4])}")
print(f"Producto de [5,5,2]: {multiplicar_lista([5,5,2])}")