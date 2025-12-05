def ordenar_descendente(juan):
    return sorted(juan, reverse=True)

print(f"Ordenar desc [5,2,8,1,9]: {ordenar_descendente([5,2,8,1,9])}")
print(f"Ordenar desc [30,10,20]: {ordenar_descendente([30,10,20])}")