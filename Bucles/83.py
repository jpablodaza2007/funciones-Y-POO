def concatenar(juan, daza=", "):
    return daza.join(juan)

print(f"Lista ['a','b','c']: {concatenar(['a','b','c'])}")
print(f"Lista con '-': {concatenar(['Hola','mundo'], '-')}")