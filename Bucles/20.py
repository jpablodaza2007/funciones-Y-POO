def funcion1(juan, daza, /):
    return juan + daza

print(funcion1(1, 2))

def funcion2(*, juan, daza):
    return juan + daza

print(funcion2(juan=1, daza=2)) 

def funcion3(juan, daza, /, pablo, *, alcazar, extra):
    return juan + daza + pablo + alcazar + extra

print(funcion3(1, 2, 3, alcazar=4, extra=5))