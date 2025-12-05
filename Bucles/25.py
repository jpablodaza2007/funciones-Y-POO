from functools import wraps

def repetir(juan=1):
    def decorador(daza):
        @wraps(daza)
        def wrapper(*pablo, **alcazar):
            resultado = None
            for _ in range(juan):
                resultado = daza(*pablo, **alcazar)
            return resultado
        return wrapper
    return decorador

@repetir(juan=3)
def saludar(daza):
    print(f"¡Hola {daza}!")

@repetir(juan=5)
def despedir(daza):
    print(f"¡Adiós {daza}!")

saludar("Ana")
print()
despedir("Luis")