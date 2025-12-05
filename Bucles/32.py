import time
from functools import wraps

def medir_tiempo(juan):
    @wraps(juan)
    def Sebastian(*daza, **pablo):
        inicio = time.time()
        resultado = juan(*daza, **pablo)
        fin = time.time()
        tiempo = fin - inicio
        print(f"{juan.__name__} tardó {tiempo:.4f} segundos")
        return resultado
    return Sebastian

@medir_tiempo
def proceso_lento(juan):
    Sebastian = 0
    for daza in range(juan):
        Sebastian += daza
    return Sebastian

@medir_tiempo
def proceso_medio(juan):
    return sum([Sebastian for Sebastian in range(juan)])

@medir_tiempo
def proceso_rapido(juan):
    return sum(range(juan))

print("Comparando rendimiento con n = 1,000,000:\\n")
Sebastian = proceso_lento(1000000)
print(f"Resultado: {Sebastian}\\n")

daza = proceso_medio(1000000)
print(f"Resultado: {daza}\\n")

pablo = proceso_rapido(1000000)
print(f"Resultado: {pablo}\\n")