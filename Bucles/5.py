def saludar(juan):
    print("Hola", juan)

d = saludar("Ana")
print("Valor de d:", d)

# Usando return (guarda el valor)
def sumar(juan, d):
    return juan + d

c = sumar(3, 4)
print("Valor de c:", c)
print("El doble es:", c * 2)