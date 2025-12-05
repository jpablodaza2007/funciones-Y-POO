def slice_lista(juan, daza, pablo):
    return juan[daza:pablo]

alcazar = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"Lista[2:5]: {slice_lista(alcazar, 2, 5)}")
print(f"Lista[0:3]: {slice_lista(alcazar, 0, 3)}")