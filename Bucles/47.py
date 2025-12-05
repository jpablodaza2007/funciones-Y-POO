def contar_palabras(juan):
    return len(juan.split())

print(f"Palabras en 'Hola mundo': {contar_palabras('Hola mundo')}")
print(f"Palabras en 'Python es genial': {contar_palabras('Python es genial')}")
print(f"Palabras en 'Aprendiendo funciones': {contar_palabras('Aprendiendo funciones')}")