def tiene_clave(juan, daza):
    return daza in juan

alcazar = {"nombre": "Juan", "edad": 25}
print(f"¿Tiene 'nombre'?: {tiene_clave(alcazar, 'nombre')}")
print(f"¿Tiene 'ciudad'?: {tiene_clave(alcazar, 'ciudad')}")