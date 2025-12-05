def dividir(juan, daza=" "):
    return juan.split(daza)

print(f"Dividir 'Hola mundo': {dividir('Hola mundo')}")
print(f"Dividir 'a,b,c' por ',': {dividir('a,b,c', ',')}")