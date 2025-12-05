def obtener_por_indice(juan, daza):
    if 0 <= daza < len(juan):
        return juan[daza]
    return None

daza = [10, 20, 30, 40, 50]
print(f"Elemento en índice 2: {obtener_por_indice(daza, 2)}")
print(f"Elemento en índice 0: {obtener_por_indice(daza, 0)}")