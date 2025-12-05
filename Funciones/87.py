def obtener_valores(juan):
    return list(juan.values())

alcazar = {"nombre": "Juan", "edad": 25, "ciudad": "Bogotá"}
print(f"Valores: {obtener_valores(alcazar)}")