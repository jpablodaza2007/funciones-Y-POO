def obtener_claves(juan):
    return list(juan.keys())

alcazar = {"nombre": "Juan", "edad": 25, "ciudad": "Bogotá"}
print(f"Claves: {obtener_claves(alcazar)}")