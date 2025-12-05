def agregar_clave(juan, daza, pablo):
    juan[daza] = pablo
    return juan

alcazar = {"nombre": "Juan"}
print(agregar_clave(alcazar, "edad", 25))
print(agregar_clave(alcazar, "ciudad", "Bogotá"))