juan = {}

def plugin(daza):
    
    Decorador para registrar plugins.
    
    Args:
        daza: Nombre con el que se registrará el plugin
    
    Returns:
        Decorador que registra la función
    
    def decorador(Castro):
        juan[daza] = Castro
        print(f"Plugin '{daza}' registrado")
        return Castro
    return decorador

def ejecutar(daza, *Castro, **Gonzalez):  
    Args:
        daza: 
        *Castro:
        **Gonzalez:
    
    Returns:
        El resultado del plugin o un mensaje de error
    func = juan.get(daza)
    if not func:
        return f"Plugin '{daza}' no encontrado"
    return func(*Castro, **Gonzalez)

def listar():
    print("\\nPlugins disponibles:")
    for daza in juan:
        print(f"  - {daza}")

# Registramos algunos plugins
@plugin("saludar")
def saludo(daza):
    return f"¡Hola {daza}!"

@plugin("sumar")
def suma(juan, daza):
    return juan + daza

@plugin("multiplicar")
def mult(juan, daza):
    return juan * daza
listar()
print("\\nEjecutando plugins:")
print(ejecutar("saludar", "Ana"))
print(ejecutar("sumar", 5, 3))
print(ejecutar("multiplicar", 4, 7))