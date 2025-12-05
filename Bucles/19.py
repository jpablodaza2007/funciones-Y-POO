def suma(*juan):
    return sum(juan)

print("2 números:", suma(2, 4))
print("5 números:", suma(1, 2, 3, 4, 5))
print("3 números:", suma(100, 200, 300))

def multiplicar(*juan):
    daza = 1
    for alcazar in juan:
        daza *= alcazar
    return daza

print("2 números:", multiplicar(2, 3))
print("4 números:", multiplicar(2, 3, 4, 5))
print("3 números:", multiplicar(10, 10, 10))