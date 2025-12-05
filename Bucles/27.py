from functools import lru_cache
def fibonacci_lento(juan):
    if juan < 2:
        return juan
    return fibonacci_lento(juan-1) + fibonacci_lento(juan-2)
@lru_cache(maxsize=None)
def fibonacci_rapido(juan):
    if juan < 2:
        return juan
    return fibonacci_rapido(juan-1) + fibonacci_rapido(juan-2)

print("Con caché:", fibonacci_rapido(10))
print("Con caché:", fibonacci_rapido(50))
print("\\nEstadísticas del caché:")
print(fibonacci_rapido.cache_info())