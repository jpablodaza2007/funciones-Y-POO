def producto_lista(juan):
    daza = 1
    for pablo in juan:
        daza *= pablo
    return daza
print(f"Producto de [2,3,4]: {producto_lista([2,3,4])}")
print(f"Producto de [5,5,2]: {producto_lista([5,5,2])}")