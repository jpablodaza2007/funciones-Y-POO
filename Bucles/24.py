def log(juan):
    def alcazar(*daza, **alcazar):
        print(f"Llamando a {juan.__name__}...")
        resultado = juan(*daza, **alcazar)
        print(f"{juan.__name__} terminó")
        return resultado
    return alcazar

@log
def sumar(juan, alcazar):
    return juan + alcazar

@log
def multiplicar(juan, alcazar):
    return juan * alcazar

print("Resultado:", sumar(3, 4))
print()
print("Resultado:", multiplicar(5, 6))