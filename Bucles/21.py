def base(juan, daza, pablo="-"):
    return str(juan) + pablo + str(daza)

def envoltura(*juan, **daza):
    print("Antes de llamar a base")
    pablo = base(*juan, **daza)
    print("Después de llamar a base")
    return pablo

print(envoltura(10, 20))
print(envoltura(5, 15, pablo="*"))