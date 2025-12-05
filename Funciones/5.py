juan = 10  # Variable global

def mi_funcion():
    daza = 5  # Variable local
    print(f"Variable local y: {daza}")
    print(f"Variable global x: {juan}")

mi_funcion()
print(f"Variable global x: {juan}")