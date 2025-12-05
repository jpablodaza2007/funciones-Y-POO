def reemplazar_elemento(juan, daza, pablo):
    if 0 <= daza < len(juan):
        juan[daza] = pablo
    return juan

alcazar = [1, 2, 3, 4, 5]
print(f"Reemplazar índice 2 con 99: {reemplazar_elemento(alcazar, 2, 99)}")